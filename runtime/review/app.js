"use strict";
const $ = id => document.getElementById(id);
const source = $("source"), output = $("output"), mode = $("mode");
const prepare = $("prepare"), copy = $("copy"), auto = $("auto");
let revision = 0, timer = null, request = null, ready = false, online = false;

function status(message, error = false) {
  $("status").textContent = message;
  $("status").dataset.error = String(error);
}
function controls() {
  prepare.disabled = !online || !source.value.trim();
  copy.disabled = !ready || !output.value.trim();
}
function invalidate() {
  revision++;
  if (timer !== null) clearTimeout(timer);
  timer = null;
  if (request) request.abort();
  request = null;
  ready = false;
  $("latency").textContent = "";
  $("count").textContent = `${source.value.trim().split(/\s+/u).filter(Boolean).length} words`;
  controls();
  status(source.value.trim() ? "Dictation changed. Prepare an updated prompt." : "Ready for dictation.");
}
async function compile() {
  if (timer !== null) clearTimeout(timer);
  timer = null;
  if (!source.value.trim() || !online) return;
  if (request) request.abort();
  const controller = new AbortController();
  request = controller;
  const current = ++revision;
  ready = false;
  controls();
  status("Preparing prompt…");
  const start = performance.now();
  try {
    const response = await fetch("/v1/chat/completions", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({model: mode.value, murmur_review: true, messages: [{role: "user", content: source.value}]}),
      signal: controller.signal
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error?.message || "Translation failed.");
    const result = data.choices?.[0]?.message?.content;
    if (typeof result !== "string" || !result.trim()) throw new Error("No prepared prompt returned.");
    if (current !== revision) return;
    output.value = result;
    ready = true;
    $("latency").textContent = `${Math.round(performance.now() - start)} ms`;
    const intent = data.murmur_intent;
    status(intent ? `${intent.status === "unresolved" ? "Not resolved by local rules" : intent.status}: ${intent.detail} Review before copying.` : "Ready. Review and copy your prompt.");
  } catch (err) {
    if (current !== revision || err.name === "AbortError") return;
    status("Could not prepare: " + err.message + " Your dictation is retained.", true);
  } finally {
    if (current === revision) {
      request = null;
      controls();
    }
  }
}
function changed() {
  invalidate();
  if (auto.checked && source.value.trim() && online) timer = setTimeout(compile, 500);
}
source.addEventListener("input", changed);
mode.addEventListener("change", changed);
auto.addEventListener("change", () => {
  if (timer !== null) clearTimeout(timer);
  timer = null;
  if (auto.checked && !ready && source.value.trim() && online) timer = setTimeout(compile, 500);
});
output.addEventListener("input", controls);
prepare.addEventListener("click", compile);
$("discard").addEventListener("click", () => {
  source.value = "";
  output.value = "";
  invalidate();
  source.focus();
});
copy.addEventListener("click", async () => {
  if (!ready || !output.value.trim()) return;
  try {
    await navigator.clipboard.writeText(output.value);
    status("Copied. Paste into your chosen editor or agent.");
  } catch {
    output.focus();
    output.select();
    status("Clipboard unavailable. Press Ctrl+C to copy selected prompt.", true);
  }
});
document.addEventListener("keydown", event => {
  if (event.ctrlKey && event.key === "Enter") {
    event.preventDefault();
    compile();
  }
});
let voiceSettings = null;
function voiceSettingsStatus(message, error = false) {
  const target = $("voice-settings-status");
  target.textContent = message;
  target.dataset.error = String(error);
}
function renderCommandPhrases() {
  if (!voiceSettings) return;
  const preset = $("voice-preset").value;
  const phrases = voiceSettings.phrases_by_preset[preset];
  const container = $("command-phrases");
  container.replaceChildren();
  for (const [action, label] of Object.entries(voiceSettings.actions)) {
    const wrapper = document.createElement("label");
    wrapper.className = "command-phrase";
    wrapper.textContent = label;
    const input = document.createElement("input");
    input.type = "text";
    input.dataset.action = action;
    input.value = phrases[action];
    input.autocomplete = "off";
    wrapper.append(input);
    container.append(wrapper);
  }
}
async function loadVoiceSettings() {
  try {
    const response = await fetch("/control/voice-commands");
    const data = await response.json();
    if (!response.ok) throw new Error(data.error?.message || "Could not load command settings.");
    voiceSettings = data;
    const select = $("voice-preset");
    select.replaceChildren();
    for (const [key, label] of Object.entries(data.presets)) {
      const option = document.createElement("option");
      option.value = key;
      option.textContent = label;
      select.append(option);
    }
    select.value = data.selected_preset;
    select.addEventListener("change", renderCommandPhrases);
    renderCommandPhrases();
    voiceSettingsStatus("Changes apply to phrase recognition configuration only.");
  } catch (error) {
    voiceSettingsStatus("Command settings unavailable: " + error.message, true);
  }
}
async function saveVoiceSettings(reset = false) {
  if (!voiceSettings) return;
  const selected = $("voice-preset").value;
  const phrases = {};
  for (const input of $("command-phrases").querySelectorAll("input[data-action]")) {
    phrases[input.dataset.action] = input.value;
  }
  try {
    const response = await fetch("/control/voice-commands", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({selected_preset: selected, phrases, reset})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error?.message || "Could not save command settings.");
    voiceSettings = data;
    renderCommandPhrases();
    voiceSettingsStatus(reset ? "Preset defaults restored and saved." : "Command phrases saved.");
  } catch (error) {
    voiceSettingsStatus("Could not save: " + error.message, true);
  }
}
$("save-commands").addEventListener("click", () => saveVoiceSettings());
$("reset-commands").addEventListener("click", () => saveVoiceSettings(true));
async function connect() {
  try {
    const response = await fetch("/v1/models");
    if (!response.ok) throw new Error("Model discovery failed.");
    const models = (await response.json()).data.map(item => item.id);
    for (const option of mode.options) option.disabled = !models.includes(option.value);
    if (mode.selectedOptions[0].disabled) {
      const available = Array.from(mode.options).find(option => !option.disabled);
      if (!available) throw new Error("No supported translation modes.");
      mode.value = available.value;
    }
    online = true;
    $("connection").textContent = "Local bridge ready";
    $("connection").dataset.ready = "true";
    if (source.value.trim()) changed();
  } catch {
    $("connection").textContent = "Bridge unavailable";
    status("Start the Murmur bridge and reload this window.", true);
  }
  controls();
}
connect();
loadVoiceSettings();
