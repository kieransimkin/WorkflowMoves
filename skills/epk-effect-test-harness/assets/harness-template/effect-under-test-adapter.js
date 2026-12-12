(function () {
  "use strict";

  // HARNESS-INTEGRATION-PENDING: connect EPKEffectProductionAdapter to the exact production effect before pre-live validation.
  let manifest = null;
  let values = {};

  function root() {
    return document.querySelector(manifest?.effect?.rootSelector || "[data-epk-effect-root]");
  }

  function formatCssValue(parameter, value) {
    if (parameter.type === "checkbox") return value ? "1" : "0";
    if (!parameter.unit || parameter.unit === "ticks") return String(value);
    return `${value}${parameter.unit}`;
  }

  function configure(nextManifest) {
    manifest = nextManifest;
    window.EPKEffectProductionAdapter?.configure?.(nextManifest);
  }

  function applyParameters(nextValues, changedId) {
    values = { ...values, ...nextValues };
    const targetRoot = root();
    if (!targetRoot) throw new Error(`Effect root not found: ${manifest?.effect?.rootSelector}`);
    for (const parameter of manifest.parameters) {
      if (!Object.prototype.hasOwnProperty.call(values, parameter.id)) continue;
      if (parameter.apply === "css-variable") targetRoot.style.setProperty(parameter.target, formatCssValue(parameter, values[parameter.id]));
    }
    if (window.EPKEffectProductionAdapter?.applyParameters) {
      window.EPKEffectProductionAdapter.applyParameters(values, changedId);
    } else {
      targetRoot.dispatchEvent(new CustomEvent("epk-effect-harness-parameters", { bubbles: true, detail: { values, changedId } }));
    }
  }

  function setMotion(sample) {
    if (window.EPKEffectProductionAdapter?.setMotion) return window.EPKEffectProductionAdapter.setMotion(sample);
    root()?.dispatchEvent(new CustomEvent("epk-effect-harness-motion", { bubbles: true, detail: sample }));
  }

  function fireCue(cue) {
    if (window.EPKEffectProductionAdapter?.fireCue) return window.EPKEffectProductionAdapter.fireCue(cue);
    root()?.dispatchEvent(new CustomEvent("dance-moves-cue", { bubbles: true, detail: cue }));
  }

  function reset() {
    if (window.EPKEffectProductionAdapter?.reset) window.EPKEffectProductionAdapter.reset();
    else root()?.removeAttribute("style");
  }

  function snapshot() {
    const production = window.EPKEffectProductionAdapter?.snapshot?.() || {};
    return { values: { ...values }, rootFound: Boolean(root()), production };
  }

  function registerCueHandlers(probe) {
    return window.EPKEffectProductionAdapter?.registerCueHandlers?.(probe) || [];
  }

  window.EPKEffectUnderTest = Object.freeze({ configure, applyParameters, setMotion, fireCue, reset, snapshot, registerCueHandlers });
})();
