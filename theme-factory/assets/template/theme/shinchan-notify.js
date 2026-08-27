/*
 * WorkBuddy Shin-chan · Notify
 * - 任务完成时弹出庆祝图（+ 可选音效）
 * - AI 澄清态时（可选）播放疑问音效
 */
(() => {
  "use strict";

  const CARD_SELECTOR = ".conversation-agent-card";
  const WAITING_QUESTION_SELECTOR = ".ask-user-question--waiting";
  const SOUND_ENABLED_KEY = "WORKBUDDY_SHINCHAN_SOUND_ENABLED";
  const VOLUME_KEY = "WORKBUDDY_SHINCHAN_SOUND_VOLUME";
  const ACTIVE_STATES = new Set(["working", "pending"]);
  const TRAILING_STATUS_SELECTOR = '[class*="_trailingStatus_"]';

  // 音效资源是可选的——如果打包时没放 wav 文件，这两个 Audio 对象加载失败但不报错
  const cheerAudio = new Audio("./assets/shinchan-cheer.wav");
  const huhAudio = new Audio("./assets/shinchan-huh.wav");
  cheerAudio.preload = "auto";
  huhAudio.preload = "auto";
  // 静默加载失败
  cheerAudio.addEventListener("error", () => {}, { once: true });
  huhAudio.addEventListener("error", () => {}, { once: true });

  const cardStates = new Map();
  let scanTimer = 0;
  let lastPlayedAt = 0;
  let questionScanInitialized = false;
  let questionWasWaiting = false;

  function isSkinEnabled() {
    return true;
  }
  function isSoundEnabled() {
    return localStorage.getItem(SOUND_ENABLED_KEY) !== "false";
  }
  function getVolume() {
    const raw = localStorage.getItem(VOLUME_KEY);
    if (raw === null) return 0.6;
    const stored = Number(raw);
    return Number.isFinite(stored) && stored >= 0 && stored <= 1 ? stored : 0.6;
  }

  function getCardKey(card) {
    const host = card.closest?.("[data-conversation-id]");
    return host?.getAttribute("data-conversation-id") || card;
  }

  function readState(card) {
    if (!(card instanceof HTMLElement)) return "unknown";
    if (card.querySelector('.status-error, [class*="_trailingStatus_"] path[fill="#F64041"]')) return "failed";
    if (card.querySelector(".status-success, .wb-icon--spin")) return "working";
    if (card.querySelector(".status-warning")) return "pending";
    if (card.querySelector(".status-completed")) return "completed";
    if (card.querySelector(".status-secondary")) return "other";

    const statusTextNode = card.querySelector('[class*="_status_"]');
    const text = (statusTextNode?.textContent || "").trim().toLowerCase();
    if (/已完成|完成|completed|complete|done/.test(text)) return "completed";
    if (/失败|错误|已终止|终止|failed|error|terminated|killed/.test(text)) return "failed";
    if (/处理中|工作中|规划中|运行中|执行中|生成中|working|planning|running/.test(text)) return "working";
    if (/等待中|排队中|pending|queued/.test(text)) return "pending";
    if (text) return "other";
    if (card.querySelector(TRAILING_STATUS_SELECTOR)) return "pending";
    return "completed";
  }

  function stopAllAudio() {
    [cheerAudio, huhAudio].forEach((a) => { a.pause(); a.currentTime = 0; });
  }

  function play(audio) {
    if (!isSoundEnabled()) return;
    if (!audio.src || audio.readyState < 2) return; // 音频文件不存在则跳过
    const now = Date.now();
    if (now - lastPlayedAt < 1200) return;
    lastPlayedAt = now;
    stopAllAudio();
    audio.volume = getVolume();
    audio.play().catch(() => {
      // 静默失败：可能是音频文件不存在（用户还没提供 wav）
    });
  }

  function showCelebration() {
    const existing = document.querySelector(".shinchan-celebration");
    if (existing) existing.remove();
    const el = document.createElement("div");
    el.className = "shinchan-celebration";
    document.body.appendChild(el);
    setTimeout(() => el.classList.add("shinchan-celebration--out"), 2000);
    setTimeout(() => el.remove(), 2600);
  }

  function playSuccess() {
    play(cheerAudio);
    if (isSkinEnabled()) showCelebration();
  }
  function playQuestion() {
    play(huhAudio);
  }

  function ensureSkinEnabled() {
    // 皮肤永远启用：移除任何可能残留的禁用标记
    document.body.removeAttribute("data-shinchan-disabled");
  }

  function scanQuestionPrompt() {
    const isWaiting = document.querySelectorAll(WAITING_QUESTION_SELECTOR).length > 0;
    if (!questionScanInitialized) {
      questionScanInitialized = true;
      questionWasWaiting = isWaiting;
      return;
    }
    if (isWaiting && !questionWasWaiting) playQuestion();
    questionWasWaiting = isWaiting;
  }

  function scan() {
    const seenKeys = new Set();
    for (const card of document.querySelectorAll(CARD_SELECTOR)) {
      const key = getCardKey(card);
      seenKeys.add(key);
      const current = readState(card);
      const previous = cardStates.get(key);
      cardStates.set(key, current);
      if (!previous || previous === current || !ACTIVE_STATES.has(previous)) continue;
      if (current === "completed") playSuccess();
    }
    for (const key of cardStates.keys()) {
      if (!seenKeys.has(key)) cardStates.delete(key);
    }
    scanQuestionPrompt();
  }

  function scheduleScan() {
    window.clearTimeout(scanTimer);
    scanTimer = window.setTimeout(scan, 60);
  }

  function start() {
    ensureSkinEnabled();
    scan();
    const observer = new MutationObserver(scheduleScan);
    observer.observe(document.body, {
      childList: true,
      subtree: true,
      characterData: true,
      attributes: true,
      attributeFilter: ["class"]
    });
    window.setInterval(scan, 1500);

    window.__SHINCHAN_TASK_SOUND__ = {
      playSuccess,
      playQuestion,
      readState,
      scan,
      setEnabled(enabled) {
        localStorage.setItem(SOUND_ENABLED_KEY, String(Boolean(enabled)));
      },
      setVolume(volume) {
        const normalized = Math.min(1, Math.max(0, Number(volume) || 0));
        localStorage.setItem(VOLUME_KEY, String(normalized));
      },
      getState() {
        return {
          soundEnabled: isSoundEnabled(),
          volume: getVolume()
        };
      }
    };
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start, { once: true });
  } else {
    start();
  }
})();