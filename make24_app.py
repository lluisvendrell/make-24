import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MAKE 24 — Laboratorio Numérico",
    page_icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' stop-color='%23fde047'/%3E%3Cstop offset='55%25' stop-color='%23eab308'/%3E%3Cstop offset='100%25' stop-color='%23ca8a04'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='8' width='56' height='48' rx='12' fill='url(%23g)' stroke='%23fef08a' stroke-width='3'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='JetBrains Mono, monospace' font-size='28' font-weight='900' fill='%231e1b04'%3E24%3C/text%3E%3C/svg%3E",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main, section.main {
            background-color: #060913 !important;
            background: #060913 !important;
            margin: 0 !important;
            padding: 0 !important;
            overflow: hidden !important;
            overscroll-behavior: none !important;
            position: fixed !important;
            inset: 0 !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            width: 100vw !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
        [data-testid="stVerticalBlock"], [data-testid="stElementContainer"], .element-container,
        [data-testid="stCustomComponentV1"], [data-testid="stIFrame"] {
            padding: 0 !important;
            margin: 0 !important;
            gap: 0 !important;
            position: fixed !important;
            inset: 0 !important;
            height: 100dvh !important;
            max-height: 100dvh !important;
            width: 100vw !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
        header[data-testid="stHeader"],
        footer,
        #MainMenu,
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        [data-testid="stSidebar"],
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
            height: 0 !important;
        }
        [data-testid="stIFrame"] iframe, iframe {
            position: fixed !important;
            inset: 0 !important;
            width: 100vw !important;
            height: 100dvh !important;
            min-height: 100dvh !important;
            max-height: 100dvh !important;
            border: none !important;
            display: block !important;
            overflow: hidden !important;
            background-color: #060913 !important;
        }
    </style>
""",
    unsafe_allow_html=True,
)

html_code = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#060913">
<title>MAKE 24 — Laboratorio Numérico</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800;900&family=JetBrains+Mono:wght@600;700;800;900&display=swap');

  :root {
    --bg-deep: #060913;
    --bg-panel: rgba(13, 19, 34, 0.94);
    --bg-card: rgba(23, 33, 56, 0.85);
    --border-subtle: rgba(148, 163, 184, 0.2);
    --accent-cyan: #38bdf8;
    --accent-gold: #fbbf24;
    --accent-emerald: #10b981;
    --accent-rose: #f43f5e;
    --accent-violet: #a855f7;
    --text-main: #f8fafc;
    --text-muted: #94a3b8;
  }

  * {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
    font-family: 'Outfit', system-ui, -apple-system, sans-serif;
  }

  html, body {
    margin: 0;
    padding: 0;
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100dvh;
    max-height: 100dvh;
    background-color: #060913;
    background: radial-gradient(circle at 50% 24%, #131e38 0%, #060913 78%);
    color: var(--text-main);
    overflow: hidden;
    overscroll-behavior: none;
    display: flex;
    flex-direction: column;
  }

  .bg-grid {
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(to right, rgba(56, 189, 248, 0.035) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(56, 189, 248, 0.035) 1px, transparent 1px);
    background-size: 44px 44px;
    pointer-events: none;
    z-index: 0;
  }

  /* Barra Superior HUD */
  .hud-top {
    position: relative;
    z-index: 40;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 7px 14px;
    padding-top: max(7px, env(safe-area-inset-top));
    background: var(--bg-panel);
    border-bottom: 1px solid var(--border-subtle);
    gap: 8px;
    flex-shrink: 0;
  }

  .player-profile { display: flex; align-items: center; gap: 8px; }

  .brand-badge {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    border: 1.5px solid #fef08a;
    border-radius: 11px;
    padding: 4px 11px;
    display: flex;
    flex-direction: column;
    align-items: center;
    line-height: 1.05;
    box-shadow: 0 6px 18px rgba(245, 158, 11, 0.32), inset 0 1px 2px rgba(255,255,255,0.45);
  }
  .brand-badge-top {
    font-size: 0.54rem;
    font-weight: 900;
    color: #fef3c7;
    letter-spacing: 0.9px;
  }
  .brand-badge-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1rem;
    font-weight: 900;
    color: #1e1b04;
  }

  .level-badge {
    background: linear-gradient(135deg, #1d4ed8, #6d28d9);
    border: 1.5px solid #a5b4fc;
    border-radius: 11px;
    padding: 4px 10px;
    font-weight: 800;
    font-size: 0.76rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    line-height: 1.1;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.32);
  }
  .level-rank-tag {
    font-size: 0.6rem;
    font-weight: 800;
    color: #fde047;
    letter-spacing: 0.3px;
    margin-top: 1px;
  }

  .xp-box { display: flex; flex-direction: column; gap: 3px; min-width: 88px; }
  .xp-labels { display: flex; justify-content: space-between; font-size: 0.66rem; font-weight: 700; color: var(--text-muted); }
  .xp-bar-bg { width: 100%; height: 6px; background: #1e293b; border-radius: 999px; overflow: hidden; }
  .xp-bar-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #38bdf8, #fbbf24); border-radius: 999px; transition: width 0.35s ease; }

  .streak-pill {
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(251, 191, 36, 0.35);
    color: #fbbf24;
    padding: 4px 8px;
    border-radius: 9px;
    font-size: 0.76rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 3px;
  }

  .difficulty-pill {
    padding: 4px 9px;
    border-radius: 9px;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.2px;
    white-space: nowrap;
    border: 1px solid rgba(52, 211, 153, 0.45);
    background: rgba(16, 185, 129, 0.14);
    color: #6ee7b7;
    cursor: pointer;
    transition: all 0.15s ease;
  }
  .difficulty-pill:hover { transform: translateY(-1px); filter: brightness(1.12); }
  .difficulty-pill.med {
    border-color: rgba(56, 189, 248, 0.45);
    background: rgba(14, 165, 233, 0.14);
    color: #bae6fd;
  }
  .difficulty-pill.hard {
    border-color: rgba(251, 191, 36, 0.5);
    background: rgba(245, 158, 11, 0.16);
    color: #fde047;
  }
  .difficulty-pill.expert {
    border-color: rgba(244, 63, 94, 0.55);
    background: rgba(225, 29, 72, 0.18);
    color: #fda4af;
  }

  .mode-pill {
    padding: 4px 9px;
    border-radius: 9px;
    font-size: 0.7rem;
    font-weight: 800;
    border: 1px solid rgba(168, 85, 247, 0.45);
    background: rgba(147, 51, 234, 0.16);
    color: #e9d5ff;
    cursor: pointer;
    white-space: nowrap;
  }
  .mode-pill.blitz {
    border-color: rgba(244, 63, 94, 0.6);
    background: rgba(225, 29, 72, 0.22);
    color: #fecdd3;
  }
  .mode-pill.sandbox {
    border-color: rgba(56, 189, 248, 0.55);
    background: rgba(2, 132, 199, 0.2);
    color: #bae6fd;
  }

  .toolbar { display: flex; align-items: center; gap: 5px; }
  button {
    background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    color: #e2e8f0;
    border: 1px solid #334155;
    padding: 6px 9px;
    border-radius: 10px;
    cursor: pointer;
    font-weight: 700;
    font-size: 0.76rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    transition: all 0.14s ease;
    white-space: nowrap;
  }
  button:hover:not(:disabled), button:active:not(:disabled) { border-color: var(--accent-cyan); color: #ffffff; transform: translateY(-1px); }
  button:disabled { opacity: 0.32; cursor: not-allowed; }
  .btn-hint { background: linear-gradient(135deg, #b45309 0%, #d97706 100%); border-color: #fbbf24; color: #fff; }
  .btn-hint:hover:not(:disabled) { border-color: #fef08a; color: #fff; }
  .btn-surrender { background: linear-gradient(135deg, #be123c 0%, #9f1239 100%); border-color: #fda4af; color: #fff; }
  .btn-surrender:hover:not(:disabled) { border-color: #ffe4e6; color: #fff; }
  .btn-primary { background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%); border-color: #60a5fa; color: #fff; }
  .btn-continue {
    width: 100%; justify-content: center; padding: 12px 18px; font-size: 0.98rem;
    border-radius: 14px; background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border-color: #6ee7b7; color: #ffffff;
  }
  #btn-notebook-toggle { display: none; }

  /* Arena principal */
  .main-arena { position: relative; flex: 1; display: flex; width: 100%; overflow: hidden; z-index: 5; }
  .stage {
    position: relative;
    flex: 1;
    height: 100%;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: clamp(6px, 1.5dvh, 14px) 14px;
  }

  #fx-canvas { position: absolute; inset: 0; pointer-events: none; z-index: 45; }

  /* Marcador Central Objetivo */
  .target-board-center {
    position: absolute;
    top: clamp(6px, 1.2dvh, 12px);
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    align-items: center;
    gap: 12px;
    background: rgba(6, 9, 19, 0.95);
    padding: 5px 18px;
    border-radius: 15px;
    border: 1.5px solid rgba(56, 189, 248, 0.48);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.6), 0 0 18px rgba(56, 189, 248, 0.16);
    z-index: 22;
    white-space: nowrap;
  }
  .target-label {
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.9px;
    color: var(--text-muted);
    text-transform: uppercase;
  }
  .target-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(1.3rem, 3dvh, 1.65rem);
    font-weight: 900;
    color: #34d399;
    text-shadow: 0 0 14px rgba(52, 211, 153, 0.45);
    line-height: 1;
  }
  .hand-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 800;
    color: #fde047;
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(251, 191, 36, 0.35);
    padding: 3px 8px;
    border-radius: 8px;
  }
  .blitz-timer {
    display: none;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    font-weight: 900;
    color: #6ee7b7;
    background: rgba(16, 185, 129, 0.18);
    border: 1px solid rgba(52, 211, 153, 0.45);
    padding: 3px 9px;
    border-radius: 8px;
  }
  .blitz-timer.visible { display: inline-flex; align-items: center; gap: 4px; }
  .blitz-timer.danger {
    color: #fecdd3;
    background: rgba(244, 63, 94, 0.28);
    border-color: #fb7185;
    animation: hintPulse 0.8s infinite;
  }

  .status-pill {
    position: absolute;
    top: clamp(46px, 7.2dvh, 56px);
    left: 50%;
    transform: translateX(-50%);
    background: rgba(13, 19, 34, 0.92);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #7dd3fc;
    font-size: 0.74rem;
    font-weight: 700;
    padding: 4px 13px;
    border-radius: 999px;
    white-space: nowrap;
    z-index: 20;
    max-width: 94%;
    overflow: hidden;
    text-overflow: ellipsis;
    transition: all 0.2s ease;
  }
  .status-pill.active-op {
    background: rgba(217, 119, 6, 0.25);
    border-color: #fbbf24;
    color: #fef08a;
  }
  .status-pill.warn {
    background: rgba(244, 63, 94, 0.22);
    border-color: #fb7185;
    color: #fecdd3;
  }

  .floating-toast {
    position: absolute;
    top: clamp(78px, 12dvh, 90px);
    left: 50%;
    transform: translateX(-50%);
    background: rgba(15, 23, 42, 0.96);
    border: 1px solid rgba(56, 189, 248, 0.45);
    color: #f8fafc;
    padding: 6px 15px;
    border-radius: 12px;
    font-size: 0.82rem;
    font-weight: 700;
    pointer-events: none;
    opacity: 0;
    transition: opacity 0.25s ease, transform 0.25s ease;
    z-index: 35;
    max-width: 92%;
    text-align: center;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
  }
  .floating-toast.show { opacity: 1; transform: translate(-50%, 4px); }
  .floating-toast.lesson {
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.97) 0%, rgba(15, 23, 42, 0.97) 100%);
    border: 2px solid #34d399;
    font-size: 0.86rem;
    padding: 8px 16px;
  }
  .floating-toast.penalty {
    background: linear-gradient(135deg, rgba(136, 19, 55, 0.97) 0%, rgba(15, 23, 42, 0.97) 100%);
    border: 2px solid #fb7185;
    color: #fecdd3;
  }

  /* =========================================================
     CLUSTER COMPACTO: EXPRESIÓN + PISTA + FICHAS + OPERADORES
     ========================================================= */
  .play-cluster {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: clamp(8px, 1.8dvh, 14px);
    margin-top: clamp(32px, 6dvh, 46px);
    padding: clamp(12px, 2.2dvh, 18px) clamp(14px, 2.6vw, 22px);
    border-radius: 24px;
    background: radial-gradient(circle at 50% 35%, rgba(30, 41, 59, 0.52) 0%, rgba(13, 19, 34, 0.88) 100%);
    border: 1.5px solid rgba(148, 163, 184, 0.22);
    box-shadow: 0 22px 54px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255,255,255,0.08);
    z-index: 15;
    max-width: 96%;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
  }
  .play-cluster.dead-end {
    border-color: rgba(244, 63, 94, 0.65);
    box-shadow: 0 22px 54px rgba(244, 63, 94, 0.18), inset 0 1px 0 rgba(255,255,255,0.08);
  }

  .expr-preview {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    justify-content: center;
    gap: 7px;
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(0.78rem, 1.8dvh, 0.9rem);
    font-weight: 800;
    color: #e2e8f0;
    background: rgba(6, 9, 19, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.18);
    padding: 5px 12px;
    border-radius: 12px;
    min-height: 30px;
    max-width: 100%;
  }
  .expr-slot {
    padding: 2px 8px;
    border-radius: 7px;
    background: rgba(30, 41, 59, 0.9);
    border: 1px dashed rgba(148, 163, 184, 0.35);
    color: #94a3b8;
  }
  .expr-slot.filled-num {
    border-style: solid;
    border-color: #60a5fa;
    background: rgba(37, 99, 235, 0.25);
    color: #bfdbfe;
  }
  .expr-slot.filled-op {
    border-style: solid;
    border-color: #fbbf24;
    background: rgba(217, 119, 6, 0.28);
    color: #fde047;
  }
  .expr-slot.awaiting {
    border-color: #34d399;
    color: #6ee7b7;
  }

  .hint-banner {
    display: none;
    align-items: center;
    gap: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    font-weight: 800;
    color: #fef08a;
    background: linear-gradient(135deg, rgba(180, 83, 9, 0.35), rgba(15, 23, 42, 0.9));
    border: 1.5px solid #fbbf24;
    padding: 5px 13px;
    border-radius: 11px;
    box-shadow: 0 0 18px rgba(245, 158, 11, 0.28);
    animation: popIn 0.24s ease;
  }
  .hint-banner.visible { display: flex; }

  .tiles-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: center;
    gap: clamp(10px, 2vw, 15px);
    min-height: clamp(82px, 14dvh, 104px);
    position: relative;
  }

  .tile-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .tile-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    font-weight: 800;
    letter-spacing: 0.4px;
    color: var(--text-muted);
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(148, 163, 184, 0.2);
    padding: 2px 7px;
    border-radius: 999px;
    max-width: 112px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
  .tile-tag.hint-tag {
    background: rgba(217, 119, 6, 0.32);
    border-color: #fbbf24;
    color: #fde047;
  }
  .tile-tag.expr-tag {
    border-color: rgba(250, 204, 21, 0.45);
    color: #fef08a;
  }

  .num-tile {
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 900;
    cursor: pointer;
    position: relative;
    user-select: none;
    -webkit-user-select: none;
    touch-action: manipulation;
    transition: transform 0.16s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.16s ease, outline 0.14s ease, opacity 0.16s ease;
  }

  .num-tile::after {
    content: "";
    position: absolute;
    top: 4px;
    left: 8px;
    right: 8px;
    height: 28%;
    border-radius: 12px 12px 50% 50%;
    background: linear-gradient(180deg, rgba(255,255,255,0.34) 0%, rgba(255,255,255,0) 100%);
    pointer-events: none;
  }

  .num-tile:hover {
    transform: translateY(-4px) scale(1.06);
    z-index: 30;
  }
  .num-tile:active {
    transform: scale(0.96);
  }

  .tile-base {
    background: linear-gradient(145deg, #60a5fa 0%, #2563eb 58%, #1d4ed8 100%);
    color: #ffffff;
    border: 2px solid #93c5fd;
    box-shadow: 0 10px 22px rgba(37, 99, 235, 0.38), inset 0 -3px 6px rgba(0, 0, 0, 0.3);
  }

  .tile-merged {
    background: linear-gradient(145deg, #fde047 0%, #eab308 55%, #ca8a04 100%);
    color: #1e1b04;
    border: 2px solid #fef08a;
    box-shadow: 0 10px 24px rgba(234, 179, 8, 0.42), inset 0 -3px 6px rgba(0, 0, 0, 0.25);
  }

  @keyframes balloonFloat {
    0%, 100% { transform: translateY(0px) rotate(-2deg); }
    50% { transform: translateY(-5px) rotate(2deg); }
  }
  .tile-neg {
    border-radius: 50% 50% 46% 46%;
    background: radial-gradient(circle at 32% 28%, #fda4af 0%, #f43f5e 52%, #9f1239 100%);
    color: #ffffff;
    border: 2px solid #fecdd3;
    box-shadow: 0 -4px 18px rgba(244, 63, 94, 0.5), inset -3px -5px 10px rgba(0,0,0,0.3);
    animation: balloonFloat 2.4s ease-in-out infinite;
    margin-bottom: 8px;
  }
  .tile-neg::after { display: none; }
  .tile-neg::before {
    content: "";
    position: absolute;
    bottom: -12px;
    left: 50%;
    width: 2px;
    height: 10px;
    background: rgba(253, 164, 175, 0.8);
    transform: translateX(-50%);
  }
  .tile-neg:hover {
    animation: none;
    transform: translateY(-5px) scale(1.07);
  }

  .tile-frac { border-style: dashed !important; }

  .tile-win24 {
    background: linear-gradient(145deg, #6ee7b7 0%, #10b981 55%, #047857 100%) !important;
    color: #022c22 !important;
    border: 2.5px solid #ecfdf5 !important;
    border-radius: 22px !important;
    box-shadow: 0 0 36px rgba(16, 185, 129, 0.75), 0 14px 30px rgba(0, 0, 0, 0.5) !important;
  }

  .num-tile.selected {
    outline: 3.5px solid #38bdf8;
    box-shadow: 0 0 28px rgba(56, 189, 248, 0.9), 0 10px 24px rgba(0, 0, 0, 0.5);
    transform: translateY(-6px) scale(1.08);
    animation: none;
    z-index: 35;
  }

  .num-tile.candidate-second {
    outline: 2.5px dashed rgba(52, 211, 153, 0.85);
    box-shadow: 0 0 18px rgba(52, 211, 153, 0.35);
  }

  @keyframes hintPulse {
    0%, 100% { box-shadow: 0 0 14px rgba(251, 191, 36, 0.55); transform: translateY(0px) scale(1); }
    50% { box-shadow: 0 0 30px rgba(251, 191, 36, 1); transform: translateY(-5px) scale(1.06); }
  }
  .num-tile.hint-target {
    outline: 3.5px solid #fbbf24 !important;
    animation: hintPulse 1.15s ease-in-out infinite;
  }

  @keyframes popIn {
    0% { transform: scale(0.45); opacity: 0; }
    70% { transform: scale(1.1); opacity: 1; }
    100% { transform: scale(1); opacity: 1; }
  }
  .tile-spawn { animation: popIn 0.28s cubic-bezier(0.22, 1, 0.36, 1); }

  /* Clon fantasma para animación de fusión entre fichas */
  .merge-flyer {
    position: fixed;
    pointer-events: none;
    z-index: 90;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 900;
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.24s ease;
  }

  /* Fila de Operadores + Botón Deshacer */
  .ops-strip {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 6px 10px;
    border-radius: 16px;
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(148, 163, 184, 0.2);
  }

  .op-btn {
    width: clamp(46px, 6vw, 54px);
    height: clamp(40px, 5.5dvh, 46px);
    border-radius: 12px;
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(1.2rem, 2.5dvh, 1.45rem);
    font-weight: 900;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    line-height: 1;
    gap: 1px;
    padding: 0;
    transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, opacity 0.14s ease;
  }
  .op-btn:disabled {
    opacity: 0.28;
    cursor: not-allowed;
    transform: none;
  }

  .op-plus {
    background: linear-gradient(145deg, rgba(56, 189, 248, 0.22), rgba(2, 132, 199, 0.36));
    border: 1.5px solid #38bdf8;
    color: #7dd3fc;
  }
  .op-minus {
    background: linear-gradient(145deg, rgba(251, 191, 36, 0.22), rgba(217, 119, 6, 0.36));
    border: 1.5px solid #fbbf24;
    color: #fde047;
  }
  .op-times {
    background: linear-gradient(145deg, rgba(16, 185, 129, 0.22), rgba(5, 150, 105, 0.36));
    border: 1.5px solid #34d399;
    color: #6ee7b7;
  }
  .op-divide {
    background: linear-gradient(145deg, rgba(244, 63, 94, 0.22), rgba(225, 29, 72, 0.36));
    border: 1.5px solid #fb7185;
    color: #fda4af;
  }

  .op-btn.active {
    transform: translateY(-2px) scale(1.07);
    box-shadow: 0 0 20px rgba(251, 191, 36, 0.7);
    outline: 2.5px solid #ffffff;
    color: #ffffff;
  }

  .op-btn.hint-op {
    outline: 3px solid #fbbf24;
    box-shadow: 0 0 22px rgba(251, 191, 36, 0.85);
  }

  .btn-undo-inline {
    height: clamp(40px, 5.5dvh, 46px);
    padding: 0 13px;
    border-radius: 12px;
    background: linear-gradient(145deg, rgba(168, 85, 247, 0.22), rgba(109, 40, 217, 0.36));
    border: 1.5px solid #c084fc;
    color: #f3e8ff;
    font-size: 0.78rem;
    font-weight: 800;
  }
  .btn-undo-inline:hover:not(:disabled) {
    border-color: #e9d5ff;
    color: #ffffff;
  }
  @keyframes undoUrgent {
    0%, 100% { box-shadow: 0 0 8px rgba(244, 63, 94, 0.45); border-color: #fb7185; }
    50% { box-shadow: 0 0 22px rgba(244, 63, 94, 0.95); border-color: #ffe4e6; transform: scale(1.04); }
  }
  .btn-undo-inline.urgent {
    background: linear-gradient(145deg, rgba(225, 29, 72, 0.45), rgba(159, 18, 57, 0.65));
    color: #fff;
    animation: undoUrgent 1.1s ease-in-out infinite;
  }

  /* Cuaderno Lateral de Pasos */
  .notebook-panel {
    width: 270px;
    background: rgba(10, 15, 28, 0.94);
    border-left: 1px solid var(--border-subtle);
    display: flex;
    flex-direction: column;
    z-index: 25;
    transition: transform 0.25s ease;
  }
  .notebook-header {
    padding: 11px 14px; font-size: 0.74rem; font-weight: 800; color: var(--text-muted);
    text-transform: uppercase; letter-spacing: 0.8px; border-bottom: 1px solid var(--border-subtle);
    display: flex; justify-content: space-between; align-items: center;
  }
  .notebook-list { flex: 1; overflow-y: auto; padding: 10px; display: flex; flex-direction: column; gap: 7px; }
  .log-item { background: rgba(30, 41, 59, 0.5); border: 1px solid rgba(148, 163, 184, 0.14); border-radius: 10px; padding: 8px 11px; }
  .log-item.active { border-color: rgba(56, 189, 248, 0.55); background: rgba(30, 41, 59, 0.88); }
  .log-item.win-step { border-color: rgba(52, 211, 153, 0.7); background: linear-gradient(135deg, rgba(6, 78, 59, 0.45), rgba(15, 23, 42, 0.9)); }
  .log-item.surrender-step { border-color: rgba(244, 63, 94, 0.65); background: linear-gradient(135deg, rgba(136, 19, 55, 0.4), rgba(15, 23, 42, 0.92)); }
  .log-meta { font-size: 0.68rem; color: var(--text-muted); margin-bottom: 2px; font-weight: 600; }
  .log-math { font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; font-weight: 800; color: #fff; }
  .log-formula { font-family: 'JetBrains Mono', monospace; font-size: 0.72rem; color: #93c5fd; margin-top: 2px; }

  /* Modal genérico (Victoria / Selector de Fase y Modo) */
  .victory-overlay {
    position: absolute; inset: 0; background: rgba(6, 9, 19, 0.76);
    backdrop-filter: blur(4px);
    display: none; align-items: center; justify-content: center; z-index: 100; padding: 16px;
  }
  .victory-modal {
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1.5px solid rgba(52, 211, 153, 0.55); border-radius: 22px;
    padding: 22px 26px; text-align: center; max-width: 420px; width: 100%;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
  }
  .stars-row { font-size: 2.1rem; letter-spacing: 5px; margin-bottom: 6px; }
  .victory-title { font-size: 0.76rem; color: #94a3b8; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; }
  .victory-sol { font-family: 'JetBrains Mono', monospace; font-size: 1.35rem; font-weight: 900; color: #34d399; margin: 6px 0 6px 0; line-height: 1.4; word-break: break-word; }
  .victory-expr { font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; color: #7dd3fc; margin-bottom: 10px; }
  .victory-stats { display: flex; justify-content: center; gap: 20px; margin: 10px 0 16px 0; font-size: 0.82rem; color: var(--text-muted); }
  .victory-stats strong { font-family: 'JetBrains Mono', monospace; font-size: 1.02rem; font-weight: 900; color: #fbbf24; }

  /* Selector de Fase y Modo */
  .config-grid {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin: 12px 0 16px 0;
    text-align: left;
  }
  .config-section-label {
    font-size: 0.7rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #94a3b8;
    margin-top: 4px;
  }
  .option-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
  }
  .option-btn {
    padding: 8px 6px;
    font-size: 0.74rem;
    border-radius: 10px;
    border: 1px solid #334155;
    background: rgba(15, 23, 42, 0.85);
    color: #cbd5e1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
  }
  .option-btn.selected {
    border-color: #38bdf8;
    background: rgba(37, 99, 235, 0.28);
    color: #ffffff;
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.3);
  }
  .tier-list {
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  .tier-btn {
    width: 100%;
    justify-content: space-between;
    padding: 8px 12px;
    font-size: 0.78rem;
  }
  .tier-btn.selected {
    border-color: #fbbf24;
    background: rgba(217, 119, 6, 0.25);
    color: #fef08a;
  }

  @media (max-width: 900px) {
    .hud-top { flex-wrap: wrap; padding: 6px 10px; gap: 6px; }
    .player-profile { width: 100%; justify-content: space-between; gap: 6px; }
    .xp-box { flex: 1; min-width: 56px; }
    .difficulty-pill { display: none; }
    .toolbar { width: 100%; justify-content: space-between; }
    .toolbar button { flex: 1; padding: 6px 7px; font-size: 0.72rem; }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .notebook-panel {
      position: fixed; top: 0; right: 0; bottom: 0; width: 270px; max-width: 82vw;
      transform: translateX(100%); z-index: 120;
    }
    .notebook-panel.open { transform: translateX(0); }

    .play-cluster { padding: 12px 10px; gap: 10px; }
    .tiles-row { gap: 9px; }
    .btn-undo-inline { padding: 0 10px; font-size: 0.74rem; }
  }
</style>
</head>
<body>
  <div class="bg-grid"></div>

  <!-- HUD SUPERIOR -->
  <div class="hud-top">
    <div class="player-profile">
      <div class="brand-badge">
        <span class="brand-badge-top">MAKE</span>
        <span class="brand-badge-num" id="brand-target-num">24</span>
      </div>
      <div class="level-badge">
        <span style="font-size: 0.55rem; color: #c7d2fe;">NIVEL <span id="player-lvl" style="font-size: 0.94rem; color: #ffffff;">1</span></span>
        <span class="level-rank-tag" id="rank-name">🌱 Aprendiz</span>
      </div>
      <div class="xp-box">
        <div class="xp-labels">
          <span>Puntos</span>
          <span id="xp-text">0/200</span>
        </div>
        <div class="xp-bar-bg">
          <div class="xp-bar-fill" id="xp-bar-fill"></div>
        </div>
      </div>
      <div class="streak-pill" title="Racha de victorias">🔥<span id="streak-val">0</span></div>
      <span class="difficulty-pill" id="diff-chip" title="Pulsa para elegir fase o modo">Fase 1 · Muy Fácil</span>
      <span class="mode-pill" id="mode-chip" title="Pulsa para cambiar modo de juego">🎯 Clásico</span>
    </div>

    <div class="toolbar">
      <button id="btn-hint" class="btn-hint" title="Pedir pista (−10 pts) (H)">💡 <span class="btn-text-hide">Pista (−10)</span></button>
      <button id="btn-surrender" class="btn-surrender" title="Bandera blanca: ver solución completa (S)">🏳️ <span class="btn-text-hide">Rendirse</span></button>
      <button id="btn-config" title="Elegir fase y modo de juego (M)">⚙️ <span class="btn-text-hide">Modo</span></button>
      <button id="btn-notebook-toggle" title="Cuaderno de pasos">📒</button>
      <button id="btn-reset" title="Reiniciar mano (R)">🔄 <span class="btn-text-hide">Reiniciar</span></button>
      <button id="btn-next" class="btn-primary" title="Nueva mano (N)">🎲 <span class="btn-text-hide">Nueva</span></button>
      <button id="btn-sound" title="Activar/silenciar sonido">🔊</button>
    </div>
  </div>

  <!-- ARENA CENTRAL + CUADERNO -->
  <div class="main-arena">
    <div class="stage" id="stage">
      <canvas id="fx-canvas"></canvas>

      <div class="target-board-center">
        <span class="target-label">🎯 Objetivo</span>
        <span class="target-value" id="target-value-el">24</span>
        <span class="hand-pill" id="target-hand-pill">6 · 4 · 1 · 1</span>
        <span class="blitz-timer" id="blitz-timer">⏱️ 45s</span>
      </div>

      <div class="status-pill" id="status-pill">1º Toca una ficha</div>
      <div class="floating-toast" id="floating-toast">Mensaje</div>

      <!-- CLUSTER COMPACTO -->
      <div class="play-cluster" id="play-cluster">
        <div class="expr-preview" id="expr-preview">
          <span class="expr-slot" id="slot-a">1º Ficha</span>
          <span id="slot-op" style="color:#64748b;">·</span>
          <span class="expr-slot" id="slot-b">Operación</span>
        </div>

        <div class="hint-banner" id="hint-banner"></div>

        <div class="tiles-row" id="tiles-row"></div>

        <div class="ops-strip">
          <button class="op-btn op-plus" data-op="+" disabled>+</button>
          <button class="op-btn op-minus" data-op="-" disabled>−</button>
          <button class="op-btn op-times" data-op="*" disabled>×</button>
          <button class="op-btn op-divide" data-op="/" disabled>÷</button>
          <button class="btn-undo-inline" id="btn-undo" disabled title="Deshacer paso (Ctrl+Z)">↩️ Deshacer</button>
        </div>
      </div>

      <!-- MODAL VICTORIA / BANDERA BLANCA -->
      <div class="victory-overlay" id="victory-overlay">
        <div class="victory-modal" id="victory-modal">
          <div class="stars-row" id="victory-icon">⭐⭐⭐</div>
          <div class="victory-title" id="victory-title">¡Objetivo Alcanzado!</div>
          <div class="victory-sol" id="victory-sol">(6 × 4) × 1 × 1 = 24</div>
          <div class="victory-expr" id="victory-expr">Mano inicial: 6 · 4 · 1 · 1</div>
          <div class="victory-stats">
            <div>Pasos:<br><strong id="vic-steps">3</strong></div>
            <div>Recompensa:<br><strong id="vic-xp">+60 XP</strong></div>
            <div>Racha:<br><strong id="vic-streak">1</strong></div>
          </div>
          <button class="btn-continue" id="btn-continue">Siguiente Mano ➔</button>
        </div>
      </div>

      <!-- MODAL SELECTOR DE MODO Y FASE -->
      <div class="victory-overlay" id="config-overlay">
        <div class="victory-modal" style="border-color: rgba(56, 189, 248, 0.55); max-width: 440px;">
          <div class="victory-title" style="color: #38bdf8;">Configuración de Laboratorio</div>
          <div class="config-grid">
            <div class="config-section-label">Modo de juego</div>
            <div class="option-row">
              <button class="option-btn" data-mode="classic">
                <span>🎯 Clásico</span>
                <span style="font-size:0.64rem; color:#94a3b8;">Objetivo 24</span>
              </button>
              <button class="option-btn" data-mode="blitz">
                <span>⏱️ Contrarreloj</span>
                <span style="font-size:0.64rem; color:#94a3b8;">45s · ×1.5 XP</span>
              </button>
              <button class="option-btn" data-mode="variable">
                <span>🎲 Variable</span>
                <span style="font-size:0.64rem; color:#94a3b8;">12, 18, 24, 36</span>
              </button>
            </div>

            <div class="config-section-label">Nivel / Dificultad</div>
            <div class="tier-list" id="tier-selector-list"></div>
          </div>
          <div style="display:flex; gap:8px;">
            <button id="btn-reset-save" style="flex:1; justify-content:center; border-color:#f43f5e; color:#fda4af;">🗑️ Borrar Progreso</button>
            <button class="btn-continue" id="btn-close-config" style="flex:1.4; padding: 10px 14px; font-size:0.88rem;">Aplicar y Jugar ✓</button>
          </div>
        </div>
      </div>
    </div>

    <div class="notebook-panel" id="notebook-panel">
      <div class="notebook-header">
        <span>📒 Cuaderno</span>
        <div style="display:flex; align-items:center; gap:8px;">
          <span id="move-count-badge" style="color: #38bdf8;">0 pasos</span>
          <button id="btn-close-notebook" style="padding:3px 7px; display:none;">✕</button>
        </div>
      </div>
      <div class="notebook-list" id="notebook-list"></div>
    </div>
  </div>

<script>
(function() {
  const EPS = 1e-6;
  const POINTS_PER_LEVEL = 200;
  const HINT_COST = 10;
  const BLITZ_SECONDS = 45;
  const STORAGE_KEY = "make24_lab_save_v1";
  const RANKS = ["🌱 Aprendiz", "⚡ Calculista", "🎯 Estratega", "🔥 Maestro 24", "👑 Gran Maestro"];

  const PROGRESSIVE_TIERS = [
    {
      level: 1,
      label: "Fase 1 · Muy Fácil",
      desc: "Parejas directas (6×4, 8×3) sin divisiones",
      cssClass: "",
      curated: [
        [6, 4, 1, 1], [8, 3, 1, 1], [4, 6, 2, 1], [3, 8, 2, 2],
        [5, 1, 4, 1], [7, 1, 3, 1], [9, 1, 3, 1], [6, 2, 2, 1],
        [4, 3, 2, 1], [8, 2, 1, 1], [5, 4, 4, 1], [6, 5, 1, 1]
      ],
      requireIntSteps: true, maxIntermediate: 30, avoidNegative: true, allowDivision: false
    },
    {
      level: 2,
      label: "Fase 2 · Fácil",
      desc: "Sumas o restas previas para formar factores",
      cssClass: "",
      curated: [
        [5, 3, 3, 1], [9, 3, 4, 1], [7, 5, 2, 1], [4, 4, 3, 2],
        [6, 3, 2, 2], [8, 4, 2, 1], [9, 6, 4, 2], [7, 2, 3, 2],
        [5, 5, 4, 4], [6, 6, 2, 1]
      ],
      requireIntSteps: true, maxIntermediate: 36, avoidNegative: true, allowDivision: true
    },
    {
      level: 3,
      label: "Fase 3 · Intermedio",
      desc: "Divisiones exactas y dos bloques combinados",
      cssClass: "med",
      curated: [
        [8, 3, 6, 2], [4, 2, 5, 1], [9, 3, 8, 1], [7, 4, 2, 2],
        [6, 4, 5, 2], [9, 5, 3, 2], [8, 6, 4, 3], [7, 3, 5, 3]
      ],
      requireIntSteps: true, maxIntermediate: 48, avoidNegative: true, allowDivision: true
    },
    {
      level: 4,
      label: "Fase 4 · Desafío",
      desc: "Números negativos o productos mayores (5×5−1)",
      cssClass: "hard",
      curated: [
        [5, 5, 2, 1], [7, 4, 4, 1], [9, 4, 3, 3],
        [8, 7, 3, 1], [6, 5, 4, 3], [9, 8, 3, 2]
      ],
      requireIntSteps: true, maxIntermediate: 81, avoidNegative: false, allowDivision: true
    },
    {
      level: 5,
      label: "Fase 5 · Experto",
      desc: "Fracciones intermedias clásicas (3,3,8,8 · 1,3,4,6)",
      cssClass: "expert",
      curated: [
        [1, 3, 4, 6], [3, 3, 8, 8], [1, 5, 5, 5],
        [2, 5, 5, 10], [4, 4, 7, 7], [2, 7, 7, 10]
      ],
      requireIntSteps: false, maxIntermediate: 200, avoidNegative: false, allowDivision: true
    }
  ];

  /* =========================================================
     PERSISTENCIA EN LOCALSTORAGE
     ========================================================= */
  let profile = { xp: 0, level: 1, streak: 0, mode: "classic", solvedCount: 0 };
  let usedSignatures = new Set();

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object") {
        profile.xp = Number(parsed.xp) || 0;
        profile.level = Math.max(1, Number(parsed.level) || 1);
        profile.streak = Number(parsed.streak) || 0;
        profile.solvedCount = Number(parsed.solvedCount) || 0;
        if (["classic", "blitz", "variable"].includes(parsed.mode)) {
          profile.mode = parsed.mode;
        }
        if (Array.isArray(parsed.usedSignatures)) {
          usedSignatures = new Set(parsed.usedSignatures.slice(-120));
        }
      }
    } catch (_) {}
  }

  function saveProgress() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        xp: profile.xp,
        level: profile.level,
        streak: profile.streak,
        mode: profile.mode,
        solvedCount: profile.solvedCount,
        usedSignatures: Array.from(usedSignatures).slice(-120)
      }));
    } catch (_) {}
  }

  loadProgress();

  /* =========================================================
     AUDIO Y PARTÍCULAS
     ========================================================= */
  let soundEnabled = true;
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  let audioCtx = null;

  function playTone(freq, type, duration, vol, delay) {
    if (!soundEnabled || !AudioCtx) return;
    try {
      if (!audioCtx) audioCtx = new AudioCtx();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type || 'sine';
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime + (delay || 0));
      gain.gain.setValueAtTime(vol || 0.1, audioCtx.currentTime + (delay || 0));
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + (delay || 0) + (duration || 0.12));
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(audioCtx.currentTime + (delay || 0));
      osc.stop(audioCtx.currentTime + (delay || 0) + (duration || 0.12));
    } catch (_) {}
  }

  const sfx = {
    pop: () => playTone(440, 'sine', 0.08, 0.11, 0),
    select: () => playTone(560, 'triangle', 0.09, 0.1, 0),
    hint: () => { playTone(660, 'sine', 0.1, 0.11, 0); playTone(880, 'sine', 0.14, 0.11, 0.07); },
    merge: () => { playTone(520, 'triangle', 0.11, 0.12, 0); playTone(780, 'triangle', 0.16, 0.12, 0.05); },
    error: () => { playTone(260, 'sawtooth', 0.16, 0.09, 0); },
    surrender: () => { playTone(392, 'sine', 0.16, 0.1, 0); playTone(311, 'sine', 0.24, 0.1, 0.12); },
    win: () => [523.25, 659.25, 783.99, 1046.50].forEach((f, i) => playTone(f, 'triangle', 0.28, 0.14, i * 0.08))
  };

  const fxCanvas = document.getElementById('fx-canvas');
  const fxCtx = fxCanvas.getContext('2d');
  let particles = [];

  function spawnParticles(x, y, colors, count, spread) {
    for (let i = 0; i < count; i++) {
      const angle = Math.random() * Math.PI * 2;
      const speed = (Math.random() * 0.7 + 0.3) * spread;
      particles.push({
        x, y,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed - 2,
        size: Math.random() * 5.5 + 3,
        color: colors[Math.floor(Math.random() * colors.length)],
        alpha: 1,
        gravity: 0.15,
        rotation: Math.random() * 360,
        vRot: (Math.random() - 0.5) * 12
      });
    }
  }

  function animateFx() {
    const stage = document.getElementById('stage');
    if (fxCanvas.width !== stage.clientWidth || fxCanvas.height !== stage.clientHeight) {
      fxCanvas.width = stage.clientWidth;
      fxCanvas.height = stage.clientHeight;
    }
    fxCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);
    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i];
      p.x += p.vx; p.y += p.vy; p.vy += p.gravity; p.rotation += p.vRot; p.alpha -= 0.017;
      if (p.alpha <= 0) { particles.splice(i, 1); continue; }
      fxCtx.save();
      fxCtx.globalAlpha = p.alpha;
      fxCtx.translate(p.x, p.y);
      fxCtx.rotate((p.rotation * Math.PI) / 180);
      fxCtx.fillStyle = p.color;
      fxCtx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * 0.65);
      fxCtx.restore();
    }
    requestAnimationFrame(animateFx);
  }
  requestAnimationFrame(animateFx);

  /* =========================================================
     MOTOR MATEMÁTICO Y SOLVER CON MÚLTIPLES RUTAS NATURALES
     ========================================================= */
  let currentTarget = 24;

  function gcd(a, b) {
    a = Math.abs(Math.round(a));
    b = Math.abs(Math.round(b));
    while (b !== 0) { const t = b; b = a % b; a = t; }
    return a || 1;
  }

  function formatNumber(val) {
    if (Math.abs(val - Math.round(val)) < 1e-7) return String(Math.round(val));
    for (const den of [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]) {
      const num = val * den;
      if (Math.abs(num - Math.round(num)) < 1e-6) {
        const nInt = Math.round(num);
        const g = gcd(Math.abs(nInt), den);
        const ns = nInt / g, ds = den / g;
        return ds === 1 ? String(ns) : ns + "/" + ds;
      }
    }
    return val.toFixed(2).replace(/\.?0+$/, '');
  }

  function applyOp(a, b, op) {
    if (op === '+') return a + b;
    if (op === '-') return a - b;
    if (op === '*') return a * b;
    if (op === '/') return Math.abs(b) < 1e-9 ? null : a / b;
    return null;
  }

  function buildCombinedExpr(tileA, tileB, opSym) {
    const left = tileA.origin === 'merged' ? `(${tileA.expr})` : tileA.expr;
    const right = tileB.origin === 'merged' ? `(${tileB.expr})` : tileB.expr;
    return `${left} ${opSym} ${right}`;
  }

  // Encuentra múltiples planes válidos y elige el más intuitivo (enteros positivos primero)
  function findBestPlans(tileObjs, targetVal, opts = {}, limit = 12) {
    const solutions = [];

    function dfs(arr, path) {
      if (solutions.length >= limit) return;
      const n = arr.length;
      if (n === 1) {
        if (Math.abs(arr[0].value - targetVal) < EPS) {
          solutions.push(path);
        }
        return;
      }
      const seenPairs = new Set();
      for (let i = 0; i < n; i++) {
        for (let j = 0; j < n; j++) {
          if (i === j) continue;
          const tA = arr[i], tB = arr[j];
          const a = tA.value, b = tB.value;
          const rem = arr.filter((_, k) => k !== i && k !== j);

          const cands = [
            { op: '+', sym: '+', res: a + b, comm: true },
            { op: '-', sym: '−', res: a - b, comm: false },
            { op: '*', sym: '×', res: a * b, comm: true }
          ];
          if (Math.abs(b) > 1e-9 && opts.allowDivision !== false) {
            cands.push({ op: '/', sym: '÷', res: a / b, comm: false });
          }

          for (const c of cands) {
            if (Math.abs(c.res) > (opts.maxIntermediate || 1e6)) continue;
            if (opts.avoidNegative && c.res < -1e-7) continue;
            if (opts.requireIntSteps && Math.abs(c.res - Math.round(c.res)) > 1e-6) continue;

            const pairKey = c.comm
              ? `${c.op}:${Math.min(a, b)}:${Math.max(a, b)}`
              : `${c.op}:${a}:${b}`;
            if (seenPairs.has(pairKey)) continue;
            seenPairs.add(pairKey);

            const resLabel = formatNumber(c.res);
            const nextExpr = buildCombinedExpr(tA, tB, c.sym);
            const stepObj = {
              uidA: tA.uid,
              uidB: tB.uid,
              labelA: tA.label,
              labelB: tB.label,
              op: c.op,
              sym: c.sym,
              resVal: c.res,
              resLabel,
              fullExpr: nextExpr,
              desc: `${tA.label} ${c.sym} ${tB.label} = ${resLabel}`
            };
            dfs(
              [...rem, { uid: null, value: c.res, label: resLabel, expr: nextExpr, origin: 'merged' }],
              [...path, stepObj]
            );
          }
        }
      }
    }

    dfs(tileObjs, []);
    if (solutions.length === 0) return [];

    // Puntuar naturalidad: preferir enteros intermedios, positivos, y evitar ×1 o ÷1 innecesarios al inicio
    function scorePlan(plan) {
      let score = 0;
      plan.forEach((step, idx) => {
        const isInt = Math.abs(step.resVal - Math.round(step.resVal)) < 1e-6;
        if (isInt) score += 20;
        if (step.resVal > 0) score += 10;
        if (Math.abs(step.resVal - targetVal) < EPS && idx === plan.length - 1) score += 15;
        if ((step.op === '*' || step.op === '/') && (step.labelB === '1' || step.labelA === '1')) {
          score -= 4;
        }
      });
      return score;
    }

    solutions.sort((p1, p2) => scorePlan(p2) - scorePlan(p1));
    return solutions;
  }

  function hasAnySolution(tileObjs, targetVal) {
    return findBestPlans(tileObjs, targetVal, {}, 1).length > 0;
  }

  function getTierForLevel(lvl) {
    return PROGRESSIVE_TIERS[Math.min(PROGRESSIVE_TIERS.length - 1, Math.max(0, lvl - 1))];
  }

  function shuffleArray(arr) {
    const copy = [...arr];
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function chooseTargetForMode() {
    if (profile.mode !== "variable") return 24;
    const targets = [12, 16, 18, 20, 24, 30, 36];
    return targets[Math.floor(Math.random() * targets.length)];
  }

  function generateProgressiveHand(lvl, targetVal) {
    const tier = getTierForLevel(lvl);

    if (targetVal === 24) {
      const shuffledCurated = shuffleArray(tier.curated);
      for (const candidate of shuffledCurated) {
        const sig = `${targetVal}:` + [...candidate].sort((a, b) => a - b).join(',');
        if (!usedSignatures.has(sig)) {
          const hand = shuffleArray(candidate);
          const plans = findBestPlans(
            hand.map((v, idx) => ({ uid: idx, value: Number(v), label: String(v), expr: String(v), origin: 'base' })),
            targetVal,
            {},
            4
          );
          if (plans.length > 0 && plans[0].length === 3) {
            usedSignatures.add(sig);
            saveProgress();
            return { hand, steps: plans[0].map(p => p.desc), tier };
          }
        }
      }
    }

    const maxDigit = lvl === 1 ? 6 : (lvl === 2 ? 8 : 9);
    for (let attempt = 0; attempt < 700; attempt++) {
      const hand = Array.from({ length: 4 }, () => Math.floor(Math.random() * maxDigit) + 1);
      const sig = `${targetVal}:` + [...hand].sort((a, b) => a - b).join(',');
      if (usedSignatures.has(sig)) continue;
      const plans = findBestPlans(
        hand.map((v, idx) => ({ uid: idx, value: Number(v), label: String(v), expr: String(v), origin: 'base' })),
        targetVal,
        {
          requireIntSteps: tier.requireIntSteps,
          maxIntermediate: tier.maxIntermediate,
          avoidNegative: tier.avoidNegative,
          allowDivision: tier.allowDivision
        },
        3
      );
      if (plans.length > 0 && plans[0].length === 3) {
        usedSignatures.add(sig);
        saveProgress();
        return { hand, steps: plans[0].map(p => p.desc), tier };
      }
    }

    usedSignatures.clear();
    const fallback = shuffleArray(tier.curated[0]);
    const plans = findBestPlans(
      fallback.map((v, idx) => ({ uid: idx, value: Number(v), label: String(v), expr: String(v), origin: 'base' })),
      24,
      {},
      2
    );
    currentTarget = 24;
    return { hand: fallback, steps: plans[0].map(p => p.desc), tier };
  }

  /* =========================================================
     DIMENSIONES RESPONSIVAS CON CLAMP EN JS
     ========================================================= */
  function computeTileDimensions(value, allVals) {
    const isMob = window.innerWidth <= 900;
    const isShort = window.innerHeight <= 680;
    const mag = Math.abs(value);
    const maxMag = Math.max(...allVals.map(v => Math.abs(v)), 9);
    const minMag = Math.min(...allVals.map(v => Math.abs(v)), 1);
    const t = Math.abs(maxMag - minMag) < 1e-6
      ? 0.5
      : Math.max(0, Math.min(1, Math.sqrt(Math.max(0, (mag - minMag) / (maxMag - minMag)))));

    const baseW = isMob ? 58 : (isShort ? 64 : 74);
    const spanW = isMob ? 30 : (isShort ? 36 : 46);
    const w = Math.round(baseW + t * spanW);
    const h = Math.round(baseW + t * (spanW - 2));
    const font = Math.round((isMob ? 18 : 21) + t * (isMob ? 9 : 12));
    return { w, h, font };
  }

  /* =========================================================
     ESTADO DE PARTIDA Y TEMPORIZADOR CONTRARRELOJ
     ========================================================= */
  let uidCounter = 1;
  let initialHand = [6, 4, 1, 1];
  let solutionSteps = [];
  let tiles = [];
  let firstUid = null;
  let selectedOp = null;
  let history = [];
  let roundCompleted = false;
  let surrendered = false;
  let isDeadEnd = false;
  let lastSpawnedUid = null;
  let activeHint = null;
  let hintCycleIdx = 0;

  let blitzRemaining = BLITZ_SECONDS;
  let blitzInterval = null;

  function stopBlitzTimer() {
    if (blitzInterval) {
      clearInterval(blitzInterval);
      blitzInterval = null;
    }
  }

  function updateBlitzUI() {
    const el = document.getElementById('blitz-timer');
    if (profile.mode !== 'blitz') {
      el.classList.remove('visible', 'danger');
      return;
    }
    el.classList.add('visible');
    el.textContent = `⏱️ ${blitzRemaining}s`;
    el.classList.toggle('danger', blitzRemaining <= 10 && !roundCompleted);
  }

  function startBlitzTimer() {
    stopBlitzTimer();
    if (profile.mode !== 'blitz') {
      updateBlitzUI();
      return;
    }
    blitzRemaining = BLITZ_SECONDS;
    updateBlitzUI();
    blitzInterval = setInterval(() => {
      if (roundCompleted || surrendered) {
        stopBlitzTimer();
        return;
      }
      blitzRemaining--;
      updateBlitzUI();
      if (blitzRemaining <= 0) {
        stopBlitzTimer();
        surrenderRound(true);
      }
    }, 1000);
  }

  let toastTimer = null;
  function showToast(msg, kind = 'neutral', duration = 2600) {
    const t = document.getElementById('floating-toast');
    t.textContent = msg;
    t.className = 'floating-toast show' + (kind === 'lesson' ? ' lesson' : (kind === 'penalty' ? ' penalty' : ''));
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove('show'), duration);
  }

  function setStatus(msg, kind = 'neutral') {
    const pill = document.getElementById('status-pill');
    pill.textContent = msg;
    pill.className = 'status-pill' + (kind === 'op' ? ' active-op' : (kind === 'warn' ? ' warn' : ''));
  }

  function clearHint() {
    activeHint = null;
    const hb = document.getElementById('hint-banner');
    hb.classList.remove('visible');
    hb.textContent = '';
  }

  function updateProfileHUD() {
    document.getElementById('player-lvl').textContent = profile.level;
    document.getElementById('xp-text').textContent = `${profile.xp}/${POINTS_PER_LEVEL}`;
    document.getElementById('xp-bar-fill').style.width = `${Math.min(100, (profile.xp / POINTS_PER_LEVEL) * 100)}%`;
    document.getElementById('streak-val').textContent = profile.streak;
    document.getElementById('rank-name').textContent = RANKS[Math.min(RANKS.length - 1, profile.level - 1)];

    const tier = getTierForLevel(profile.level);
    const diffChip = document.getElementById('diff-chip');
    diffChip.textContent = tier.label;
    diffChip.className = 'difficulty-pill' + (tier.cssClass ? ' ' + tier.cssClass : '');

    const modeChip = document.getElementById('mode-chip');
    if (profile.mode === 'blitz') {
      modeChip.textContent = '⏱️ Contrarreloj';
      modeChip.className = 'mode-pill blitz';
    } else if (profile.mode === 'variable') {
      modeChip.textContent = '🎲 Variable';
      modeChip.className = 'mode-pill sandbox';
    } else {
      modeChip.textContent = '🎯 Clásico';
      modeChip.className = 'mode-pill';
    }

    document.getElementById('target-value-el').textContent = String(currentTarget);
    document.getElementById('brand-target-num').textContent = String(currentTarget);
    document.getElementById('target-hand-pill').textContent = initialHand.join(' · ');
    updateBlitzUI();
  }

  function addXP(pts) {
    profile.xp += pts;
    while (profile.xp >= POINTS_PER_LEVEL) {
      profile.xp -= POINTS_PER_LEVEL;
      profile.level++;
      const nextTier = getTierForLevel(profile.level);
      showToast(`🎉 ¡Subiste a Nivel ${profile.level}! (${nextTier.label})`, 'lesson', 3400);
    }
    saveProgress();
    updateProfileHUD();
  }

  function spendXP(pts) {
    if (profile.xp >= pts) {
      profile.xp -= pts;
      saveProgress();
      updateProfileHUD();
      return true;
    }
    if (profile.level > 1) {
      profile.level--;
      profile.xp = Math.max(0, POINTS_PER_LEVEL + profile.xp - pts);
      saveProgress();
      updateProfileHUD();
      return true;
    }
    return false;
  }

  function startNewRound() {
    currentTarget = chooseTargetForMode();
    const generated = generateProgressiveHand(profile.level, currentTarget);
    initialHand = generated.hand;
    solutionSteps = generated.steps;
    resetCurrentHand(true);
  }

  function resetCurrentHand(isFreshRound = false) {
    if (!isFreshRound && !roundCompleted && !surrendered && history.length > 0) {
      profile.streak = 0;
      saveProgress();
    }
    roundCompleted = false;
    surrendered = false;
    isDeadEnd = false;
    hintCycleIdx = 0;
    clearHint();
    tiles = initialHand.map(n => ({
      uid: uidCounter++,
      value: Number(n),
      label: String(n),
      expr: String(n),
      origin: 'base'
    }));
    firstUid = null;
    selectedOp = null;
    history = [];
    lastSpawnedUid = null;
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('btn-undo').disabled = true;
    setStatus("1º Toca una ficha");
    updateProfileHUD();
    renderAll();
    if (isFreshRound) startBlitzTimer();
  }

  function evaluateDeadEndState() {
    if (roundCompleted || surrendered || tiles.length <= 1) {
      isDeadEnd = false;
      return;
    }
    isDeadEnd = !hasAnySolution(tiles, currentTarget);
  }

  function undoStep() {
    if (history.length === 0 || roundCompleted || surrendered) return;
    clearHint();
    const last = history.pop();
    tiles = last.snapshot.map(t => ({ ...t }));
    firstUid = null;
    selectedOp = null;
    lastSpawnedUid = null;
    evaluateDeadEndState();
    document.getElementById('btn-undo').disabled = history.length === 0;
    sfx.pop();
    setStatus(`↩️ Deshecho: ${last.desc} — 1º Toca una ficha`);
    renderAll();
  }

  function requestHint() {
    if (roundCompleted || surrendered || tiles.length <= 1) return;

    const plans = findBestPlans(tiles, currentTarget, {}, 8);

    // Si ya hay pista activa, rotar gratis entre soluciones alternativas del mismo estado
    if (activeHint && plans.length > 1) {
      hintCycleIdx = (hintCycleIdx + 1) % plans.length;
      const altStep = plans[hintCycleIdx][0];
      activeHint = { uidA: altStep.uidA, uidB: altStep.uidB, op: altStep.op };
      const hb = document.getElementById('hint-banner');
      hb.textContent = `💡 Ruta ${hintCycleIdx + 1}/${plans.length}: ${altStep.labelA} ${altStep.sym} ${altStep.labelB} (= ${altStep.resLabel})`;
      sfx.select();
      renderAll();
      return;
    } else if (activeHint) {
      sfx.select();
      return;
    }

    const totalPoints = (profile.level - 1) * POINTS_PER_LEVEL + profile.xp;
    if (totalPoints < HINT_COST) {
      sfx.error();
      showToast(`⚠️ Necesitas al menos ${HINT_COST} puntos para pedir una pista`, 'penalty', 2600);
      return;
    }

    spendXP(HINT_COST);
    showToast(`💡 Pista activada (−${HINT_COST} puntos)`, 'penalty', 2200);

    const hb = document.getElementById('hint-banner');

    if (!plans || plans.length === 0) {
      sfx.error();
      clearHint();
      isDeadEnd = true;
      hb.textContent = `⚠️ Desde aquí no se puede llegar a ${currentTarget} — pulsa ↩️ Deshacer`;
      hb.classList.add('visible');
      setStatus("⚠️ Callejón sin salida — usa Deshacer", "warn");
      renderAll();
      return;
    }

    hintCycleIdx = 0;
    const nextStep = plans[0][0];
    activeHint = {
      uidA: nextStep.uidA,
      uidB: nextStep.uidB,
      op: nextStep.op
    };
    sfx.hint();
    const extraTag = plans.length > 1 ? ` · (${plans.length} rutas, toca 💡 para alternar)` : '';
    hb.textContent = `💡 Prueba: ${nextStep.labelA} ${nextStep.sym} ${nextStep.labelB} (= ${nextStep.resLabel})${extraTag}`;
    hb.classList.add('visible');
    setStatus(`💡 Pista (−${HINT_COST} pts): toca ${nextStep.labelA}, luego ${nextStep.sym} y luego ${nextStep.labelB}`, "op");
    renderAll();
  }

  function surrenderRound(byTimeout = false) {
    if (roundCompleted || surrendered) return;
    stopBlitzTimer();
    clearHint();
    surrendered = true;
    roundCompleted = true;
    isDeadEnd = false;
    profile.streak = 0;
    saveProgress();
    firstUid = null;
    selectedOp = null;
    updateProfileHUD();
    sfx.surrender();
    setStatus(byTimeout ? "⏱️ ¡Tiempo agotado! — solución revelada" : "🏳️ Bandera blanca — solución revelada", "warn");

    history = solutionSteps.map(s => ({ snapshot: [], desc: s, formula: s }));
    document.getElementById('btn-undo').disabled = true;
    renderAll();

    const modal = document.getElementById('victory-modal');
    modal.style.borderColor = 'rgba(244, 63, 94, 0.65)';
    document.getElementById('victory-icon').textContent = byTimeout ? '⏱️' : '🏳️';
    document.getElementById('victory-title').textContent = byTimeout ? 'Tiempo Agotado · Solución' : 'Bandera Blanca · Solución';
    const solEl = document.getElementById('victory-sol');
    solEl.style.color = '#fde047';
    solEl.style.fontSize = '1.12rem';
    solEl.innerHTML = solutionSteps.map((s, i) => `Paso ${i + 1}: ${s}`).join('<br>');
    document.getElementById('victory-expr').textContent = `Mano inicial: ${initialHand.join(' · ')} → Objetivo ${currentTarget}`;
    document.getElementById('vic-steps').textContent = '3';
    document.getElementById('vic-xp').textContent = '+0 XP';
    document.getElementById('vic-streak').textContent = '0';

    setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 220);
  }

  /* =========================================================
     ANIMACIÓN VISUAL DE FUSIÓN ENTRE DOS FICHAS
     ========================================================= */
  function animateTileMerge(uidA, uidB, onComplete) {
    const elA = document.querySelector(`.num-tile[data-uid="${uidA}"]`);
    const elB = document.querySelector(`.num-tile[data-uid="${uidB}"]`);
    if (!elA || !elB) {
      onComplete();
      return;
    }

    const rectA = elA.getBoundingClientRect();
    const rectB = elB.getBoundingClientRect();

    const flyer = elB.cloneNode(true);
    flyer.className = 'merge-flyer ' + Array.from(elB.classList).filter(c => c.startsWith('tile-')).join(' ');
    flyer.style.left = rectB.left + 'px';
    flyer.style.top = rectB.top + 'px';
    flyer.style.width = rectB.width + 'px';
    flyer.style.height = rectB.height + 'px';
    flyer.style.fontSize = elB.style.fontSize;
    document.body.appendChild(flyer);

    elB.style.opacity = '0.15';

    const dx = (rectA.left + rectA.width / 2) - (rectB.left + rectB.width / 2);
    const dy = (rectA.top + rectA.height / 2) - (rectB.top + rectB.height / 2);

    requestAnimationFrame(() => {
      flyer.style.transform = `translate(${dx}px, ${dy}px) scale(0.55)`;
      flyer.style.opacity = '0.2';
    });

    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const impactX = rectA.left - stageRect.left + rectA.width / 2;
    const impactY = rectA.top - stageRect.top + rectA.height / 2;

    setTimeout(() => {
      flyer.remove();
      onComplete(impactX, impactY);
    }, 220);
  }

  function executeMerge(uidA, uidB, op) {
    const idxA = tiles.findIndex(t => t.uid === uidA);
    const idxB = tiles.findIndex(t => t.uid === uidB);
    if (idxA === -1 || idxB === -1 || idxA === idxB) return;

    const tileA = tiles[idxA];
    const tileB = tiles[idxB];
    const resVal = applyOp(tileA.value, tileB.value, op);

    if (resVal === null || !Number.isFinite(resVal) || Math.abs(resVal) > 1e7) {
      sfx.error();
      setStatus("⚠️ Operación no válida — elige otro operador o ficha", "warn");
      selectedOp = null;
      renderAll();
      return;
    }

    clearHint();

    const opSym = { '+': '+', '-': '−', '*': '×', '/': '÷' }[op];
    const combinedExpr = buildCombinedExpr(tileA, tileB, opSym);
    const desc = `${tileA.label} ${opSym} ${tileB.label} = ${formatNumber(resVal)}`;
    const formulaDesc = `${combinedExpr} = ${formatNumber(resVal)}`;

    animateTileMerge(uidA, uidB, (impactX, impactY) => {
      history.push({
        snapshot: tiles.map(t => ({ ...t })),
        desc,
        formula: formulaDesc
      });
      document.getElementById('btn-undo').disabled = false;

      const newUid = uidCounter++;
      lastSpawnedUid = newUid;
      const mergedTile = {
        uid: newUid,
        value: resVal,
        label: formatNumber(resVal),
        expr: combinedExpr,
        origin: 'merged'
      };

      const nextTiles = [];
      for (let i = 0; i < tiles.length; i++) {
        if (i === idxA) nextTiles.push(mergedTile);
        else if (i !== idxB) nextTiles.push(tiles[i]);
      }

      tiles = nextTiles;
      firstUid = null;
      selectedOp = null;

      const stageRect = document.getElementById('stage').getBoundingClientRect();
      const clusterRect = document.getElementById('play-cluster').getBoundingClientRect();
      const cx = impactX ?? (clusterRect.left - stageRect.left + clusterRect.width / 2);
      const cy = impactY ?? (clusterRect.top - stageRect.top + clusterRect.height / 2);

      if (tiles.length === 1 && Math.abs(tiles[0].value - currentTarget) < EPS) {
        stopBlitzTimer();
        roundCompleted = true;
        isDeadEnd = false;
        profile.streak++;
        profile.solvedCount++;

        const baseXP = 60 + Math.min(40, profile.streak * 5);
        const blitzBonus = profile.mode === 'blitz' ? Math.round(baseXP * 0.5) + blitzRemaining : 0;
        const earned = baseXP + blitzBonus;

        addXP(earned);
        sfx.win();
        setStatus(`🎉 ¡Objetivo ${currentTarget} alcanzado! ${formulaDesc}`);
        spawnParticles(cx - 70, cy, ['#34d399', '#fbbf24', '#38bdf8', '#ffffff'], 45, 9);
        spawnParticles(cx + 70, cy, ['#34d399', '#fbbf24', '#f472b6', '#ffffff'], 45, 9);

        const modal = document.getElementById('victory-modal');
        modal.style.borderColor = 'rgba(52, 211, 153, 0.55)';
        document.getElementById('victory-icon').textContent = '⭐⭐⭐';
        document.getElementById('victory-title').textContent = `¡Objetivo ${currentTarget} Alcanzado!`;
        const solEl = document.getElementById('victory-sol');
        solEl.style.color = '#34d399';
        solEl.style.fontSize = formulaDesc.length > 22 ? '1.22rem' : '1.52rem';
        solEl.textContent = formulaDesc;
        document.getElementById('victory-expr').textContent = `Mano inicial: ${initialHand.join(' · ')} · Resueltas: ${profile.solvedCount}`;
        document.getElementById('vic-steps').textContent = String(history.length);
        document.getElementById('vic-xp').textContent = `+${earned} XP`;
        document.getElementById('vic-streak').textContent = String(profile.streak);
        renderAll();
        setTimeout(() => { document.getElementById('victory-overlay').style.display = 'flex'; }, 420);
      } else if (tiles.length === 1) {
        isDeadEnd = true;
        sfx.error();
        setStatus(`Resultado final: ${formatNumber(tiles[0].value)} ≠ ${currentTarget} — pulsa ↩️ Deshacer`, "warn");
        spawnParticles(cx, cy, ['#fb7185', '#fbbf24'], 18, 5);
        renderAll();
      } else {
        evaluateDeadEndState();
        if (isDeadEnd) {
          sfx.error();
          setStatus(`⚠️ Sin combinación posible hacia ${currentTarget} — pulsa ↩️ Deshacer`, "warn");
          spawnParticles(cx, cy, ['#fb7185', '#fda4af'], 16, 4.5);
        } else {
          sfx.merge();
          setStatus(`${desc} — 1º Toca una ficha`);
          spawnParticles(cx, cy, resVal < 0 ? ['#fb7185', '#fda4af', '#ffffff'] : ['#fde047', '#38bdf8', '#ffffff'], 24, 6);
        }
        renderAll();
      }
    });
  }

  function onTileClick(uid) {
    if (tiles.length <= 1 || roundCompleted || surrendered) return;
    const tObj = tiles.find(t => t.uid === uid);
    if (!tObj) return;

    if (firstUid === null) {
      firstUid = uid;
      selectedOp = null;
      sfx.select();
      setStatus(`2º Elige una operación (+, −, ×, ÷) para ${tObj.expr}`, "op");
      renderAll();
      return;
    }

    if (firstUid === uid) {
      firstUid = null;
      selectedOp = null;
      sfx.pop();
      setStatus(isDeadEnd ? `⚠️ Sin combinación posible hacia ${currentTarget} — pulsa ↩️ Deshacer` : "1º Toca una ficha", isDeadEnd ? "warn" : "neutral");
      renderAll();
      return;
    }

    if (selectedOp === null) {
      sfx.error();
      const firstObj = tiles.find(t => t.uid === firstUid);
      setStatus(`2º Primero toca una operación (+, −, ×, ÷) tras ${firstObj.label}`, "warn");
      renderAll();
      return;
    }

    executeMerge(firstUid, uid, selectedOp);
  }

  function onOpClick(op) {
    if (tiles.length <= 1 || roundCompleted || surrendered) return;

    if (firstUid === null) {
      sfx.error();
      setStatus("1º Toca primero una ficha antes de elegir operación", "warn");
      renderAll();
      return;
    }

    const sym = { '+': '+', '-': '−', '*': '×', '/': '÷' }[op];
    if (selectedOp === op) {
      selectedOp = null;
      sfx.pop();
      const firstObj = tiles.find(t => t.uid === firstUid);
      setStatus(`2º Elige una operación (+, −, ×, ÷) para ${firstObj.label}`, "op");
      renderAll();
      return;
    }

    selectedOp = op;
    sfx.select();
    const firstObj = tiles.find(t => t.uid === firstUid);
    setStatus(`3º Toca la otra ficha para: ${firstObj.expr} ${sym} ?`, "op");
    renderAll();
  }

  function getTileVisualClass(tile) {
    if (tiles.length === 1 && Math.abs(tile.value - currentTarget) < EPS) return 'tile-win24';
    const isFrac = tile.label.includes('/');
    const base = tile.value < 0
      ? 'tile-neg'
      : (tile.origin === 'merged' ? 'tile-merged' : 'tile-base');
    return isFrac ? `${base} tile-frac` : base;
  }

  function renderExprPreview() {
    const slotA = document.getElementById('slot-a');
    const slotOp = document.getElementById('slot-op');
    const slotB = document.getElementById('slot-b');

    const firstObj = firstUid !== null ? tiles.find(t => t.uid === firstUid) : null;
    const opSym = selectedOp ? { '+': '+', '-': '−', '*': '×', '/': '÷' }[selectedOp] : null;

    if (!firstObj) {
      slotA.className = 'expr-slot';
      slotA.textContent = '1º Ficha';
      slotOp.textContent = '·';
      slotOp.style.color = '#64748b';
      slotB.className = 'expr-slot';
      slotB.textContent = 'Operación';
    } else if (!opSym) {
      slotA.className = 'expr-slot filled-num';
      slotA.textContent = firstObj.origin === 'merged' ? `(${firstObj.expr})` : firstObj.expr;
      slotOp.textContent = '➔';
      slotOp.style.color = '#fbbf24';
      slotB.className = 'expr-slot awaiting';
      slotB.textContent = '2º Operación';
    } else {
      slotA.className = 'expr-slot filled-num';
      slotA.textContent = firstObj.origin === 'merged' ? `(${firstObj.expr})` : firstObj.expr;
      slotOp.textContent = opSym;
      slotOp.style.color = '#fde047';
      slotB.className = 'expr-slot filled-op';
      slotB.textContent = '3º Otra ficha';
    }
  }

  function renderAll() {
    const cluster = document.getElementById('play-cluster');
    cluster.classList.toggle('dead-end', isDeadEnd && !roundCompleted);

    const undoBtn = document.getElementById('btn-undo');
    undoBtn.classList.toggle('urgent', isDeadEnd && history.length > 0 && !roundCompleted);

    const row = document.getElementById('tiles-row');
    row.querySelectorAll('.tile-wrap').forEach(el => el.remove());

    const allVals = [...tiles.map(t => t.value), ...initialHand];

    tiles.forEach(tile => {
      const { w, h, font } = computeTileDimensions(tile.value, allVals);
      const wrap = document.createElement('div');
      wrap.className = 'tile-wrap';

      const isWin = tiles.length === 1 && Math.abs(tile.value - currentTarget) < EPS;
      const isFirst = firstUid === tile.uid;
      const isSecondCandidate = firstUid !== null && selectedOp !== null && !isFirst && !roundCompleted;
      const isHintA = activeHint && activeHint.uidA === tile.uid;
      const isHintB = activeHint && activeHint.uidB === tile.uid;

      const tag = document.createElement('div');
      tag.className = 'tile-tag'
        + ((isHintA || isHintB) ? ' hint-tag' : '')
        + (tile.origin === 'merged' && !isWin && !isFirst && !isHintA && !isHintB ? ' expr-tag' : '');

      if (isWin) {
        tag.textContent = `★ OBJETIVO ${currentTarget}`;
      } else if (isFirst) {
        tag.textContent = '1ª FICHA';
      } else if (isHintA) {
        tag.textContent = '💡 1º ESTA';
      } else if (isHintB) {
        tag.textContent = '💡 2º ESTA';
      } else if (isSecondCandidate) {
        tag.textContent = '2ª FICHA';
      } else if (tile.origin === 'merged') {
        tag.textContent = tile.expr;
        tag.title = tile.expr;
      } else {
        tag.textContent = tile.value < 0 ? 'GLOBO (−)' : 'FICHA';
      }

      const box = document.createElement('div');
      box.className = 'num-tile ' + getTileVisualClass(tile)
        + (isFirst ? ' selected' : '')
        + (isSecondCandidate ? ' candidate-second' : '')
        + ((isHintA || isHintB) && !isFirst ? ' hint-target' : '')
        + (tile.uid === lastSpawnedUid ? ' tile-spawn' : '');
      box.dataset.uid = tile.uid;
      box.style.width = w + 'px';
      box.style.height = h + 'px';
      box.style.fontSize = font + 'px';
      box.textContent = tile.label;

      box.addEventListener('click', () => onTileClick(tile.uid));

      wrap.appendChild(tag);
      wrap.appendChild(box);
      row.appendChild(wrap);
    });

    lastSpawnedUid = null;

    const canPickOp = firstUid !== null && tiles.length > 1 && !roundCompleted && !surrendered;
    document.querySelectorAll('.op-btn').forEach(btn => {
      btn.disabled = !canPickOp;
      btn.classList.toggle('active', canPickOp && btn.dataset.op === selectedOp);
      btn.classList.toggle('hint-op', Boolean(activeHint && btn.dataset.op === activeHint.op));
    });

    const totalPoints = (profile.level - 1) * POINTS_PER_LEVEL + profile.xp;
    const disableHelp = roundCompleted || surrendered;
    document.getElementById('btn-surrender').disabled = disableHelp;
    document.getElementById('btn-hint').disabled = disableHelp || (!activeHint && totalPoints < HINT_COST);

    renderExprPreview();
    renderHistory();
  }

  function renderHistory() {
    const list = document.getElementById('notebook-list');
    document.getElementById('move-count-badge').textContent = `${history.length} paso${history.length === 1 ? '' : 's'}`;
    list.innerHTML = '';

    if (history.length === 0) {
      const empty = document.createElement('div');
      empty.className = 'log-item';
      empty.innerHTML = `<div class="log-meta">Mano inicial · Objetivo ${currentTarget}</div><div class="log-math">${initialHand.join(' , ')}</div>`;
      list.appendChild(empty);
      return;
    }

    history.forEach((step, idx) => {
      const isLast = idx === history.length - 1;
      const item = document.createElement('div');
      const stateClass = surrendered ? ' surrender-step' : (isLast && roundCompleted ? ' win-step' : (isLast ? ' active' : ''));
      item.className = 'log-item' + stateClass;
      const showFormula = step.formula && step.formula !== step.desc;
      item.innerHTML = `<div class="log-meta">${surrendered ? 'Solución · ' : ''}Paso ${idx + 1}</div>`
        + `<div class="log-math">${step.desc}</div>`
        + (showFormula ? `<div class="log-formula">${step.formula}</div>` : '');
      list.appendChild(item);
    });
    list.scrollTop = list.scrollHeight;
  }

  /* =========================================================
     MODAL DE CONFIGURACIÓN (MODO Y SELECCIÓN DE FASE)
     ========================================================= */
  let draftMode = profile.mode;
  let draftLevel = profile.level;

  function openConfigModal() {
    draftMode = profile.mode;
    draftLevel = Math.min(5, profile.level);
    renderConfigModal();
    document.getElementById('config-overlay').style.display = 'flex';
  }

  function renderConfigModal() {
    document.querySelectorAll('#config-overlay .option-btn').forEach(btn => {
      btn.classList.toggle('selected', btn.dataset.mode === draftMode);
    });

    const list = document.getElementById('tier-selector-list');
    list.innerHTML = '';
    PROGRESSIVE_TIERS.forEach(t => {
      const btn = document.createElement('button');
      btn.className = 'tier-btn' + (draftLevel === t.level ? ' selected' : '');
      btn.innerHTML = `<span><strong>${t.label}</strong></span><span style="font-size:0.68rem; color:#94a3b8;">${t.desc}</span>`;
      btn.addEventListener('click', () => {
        draftLevel = t.level;
        renderConfigModal();
      });
      list.appendChild(btn);
    });
  }

  document.querySelectorAll('#config-overlay .option-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      draftMode = btn.dataset.mode;
      renderConfigModal();
    });
  });

  document.getElementById('btn-close-config').addEventListener('click', () => {
    profile.mode = draftMode;
    profile.level = draftLevel;
    saveProgress();
    document.getElementById('config-overlay').style.display = 'none';
    sfx.pop();
    startNewRound();
  });

  document.getElementById('btn-reset-save').addEventListener('click', () => {
    profile = { xp: 0, level: 1, streak: 0, mode: "classic", solvedCount: 0 };
    usedSignatures.clear();
    saveProgress();
    document.getElementById('config-overlay').style.display = 'none';
    sfx.pop();
    showToast("🗑️ Progreso reiniciado a Nivel 1", "neutral", 2200);
    startNewRound();
  });

  document.getElementById('btn-config').addEventListener('click', openConfigModal);
  document.getElementById('diff-chip').addEventListener('click', openConfigModal);
  document.getElementById('mode-chip').addEventListener('click', openConfigModal);

  document.querySelectorAll('.op-btn').forEach(btn => {
    btn.addEventListener('click', () => onOpClick(btn.dataset.op));
  });

  document.getElementById('btn-undo').addEventListener('click', undoStep);
  document.getElementById('btn-surrender').addEventListener('click', () => surrenderRound(false));
  document.getElementById('btn-reset').addEventListener('click', () => { sfx.pop(); resetCurrentHand(false); });
  document.getElementById('btn-next').addEventListener('click', () => { sfx.pop(); startNewRound(); });
  document.getElementById('btn-continue').addEventListener('click', () => { sfx.pop(); startNewRound(); });
  document.getElementById('btn-hint').addEventListener('click', requestHint);

  document.getElementById('btn-sound').addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
  });

  document.getElementById('btn-notebook-toggle').addEventListener('click', () => {
    document.getElementById('notebook-panel').classList.toggle('open');
  });
  document.getElementById('btn-close-notebook').addEventListener('click', () => {
    document.getElementById('notebook-panel').classList.remove('open');
  });

  function checkResponsive() {
    const isMob = window.innerWidth <= 900;
    document.getElementById('btn-close-notebook').style.display = isMob ? 'flex' : 'none';
    if (!isMob) document.getElementById('notebook-panel').classList.remove('open');
  }
  window.addEventListener('resize', () => { checkResponsive(); renderAll(); });
  checkResponsive();

  window.addEventListener('keydown', e => {
    if (document.getElementById('config-overlay').style.display === 'flex') return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') {
      e.preventDefault();
      undoStep();
      return;
    }
    const k = e.key.toLowerCase();
    if (k === '+' || k === '=') { e.preventDefault(); onOpClick('+'); }
    else if (k === '-') { e.preventDefault(); onOpClick('-'); }
    else if (k === '*' || k === 'x') { e.preventDefault(); onOpClick('*'); }
    else if (k === '/') { e.preventDefault(); onOpClick('/'); }
    else if (k === 'h') { e.preventDefault(); requestHint(); }
    else if (k === 's') { e.preventDefault(); surrenderRound(false); }
    else if (k === 'r') { e.preventDefault(); resetCurrentHand(false); }
    else if (k === 'n') { e.preventDefault(); startNewRound(); }
    else if (k === 'm') { e.preventDefault(); openConfigModal(); }
    else if (['1', '2', '3', '4'].includes(k)) {
      const idx = parseInt(k, 10) - 1;
      if (tiles[idx]) onTileClick(tiles[idx].uid);
    }
  });

  startNewRound();
})();
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
