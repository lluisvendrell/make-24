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

html_code = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#060913">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' stop-color='%23fde047'/%3E%3Cstop offset='55%25' stop-color='%23eab308'/%3E%3Cstop offset='100%25' stop-color='%23ca8a04'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='8' width='56' height='48' rx='12' fill='url(%23g)' stroke='%23fef08a' stroke-width='3'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='JetBrains Mono, monospace' font-size='28' font-weight='900' fill='%231e1b04'%3E24%3C/text%3E%3C/svg%3E">
<title>Make 24 — Laboratorio Numérico</title>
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
    --accent-amber: #f59e0b;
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
    background: radial-gradient(circle at 50% 18%, #131e38 0%, #060913 78%);
    color: var(--text-main);
    overflow: hidden;
    overscroll-behavior: none;
    display: flex;
    flex-direction: column;
    transition: background 0.55s ease;
  }

  /* Tema especial y vibrante para Partida Sorpresa */
  body.surprise-theme {
    background: radial-gradient(circle at 50% 22%, #581c1c 0%, #3b0d2a 46%, #140510 92%);
  }
  body.surprise-theme .bg-grid {
    background-image:
      linear-gradient(to right, rgba(251, 191, 36, 0.085) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(244, 63, 94, 0.085) 1px, transparent 1px);
  }
  body.surprise-theme .hud-top {
    background: rgba(34, 9, 20, 0.94);
    border-color: rgba(251, 191, 36, 0.36);
  }
  body.surprise-theme .target-board-center {
    border-color: rgba(251, 191, 36, 0.72);
    box-shadow: 0 10px 32px rgba(225, 29, 72, 0.35), 0 0 22px rgba(251, 191, 36, 0.25);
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
    transition: background-image 0.5s ease;
  }

  /* =========================================================
     PORTADA INICIAL DE MODOS (#splash-screen)
     ========================================================= */
  #splash-screen {
    position: fixed;
    inset: 0;
    background: radial-gradient(circle at 50% 28%, #162342 0%, #050811 85%);
    z-index: 200;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px;
    overflow-y: auto;
    transition: opacity 0.28s ease, transform 0.28s ease;
  }
  #splash-screen.hidden {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transform: scale(1.03);
  }

  .app-logo-badge {
    width: 78px;
    height: 78px;
    border-radius: 22px;
    background: linear-gradient(145deg, #fbbf24 0%, #d97706 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 2.25rem;
    font-weight: 900;
    color: #1e1b04;
    border: 2px solid #fef08a;
    box-shadow: 0 18px 40px rgba(245, 158, 11, 0.35), inset 0 2px 4px rgba(255,255,255,0.5);
    margin-bottom: 12px;
    flex-shrink: 0;
  }

  .app-title {
    font-size: 2.3rem;
    font-weight: 900;
    letter-spacing: -0.5px;
    margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #93c5fd 50%, #fbbf24 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  .app-subtitle {
    color: var(--text-muted);
    font-size: 0.94rem;
    margin: 6px 0 20px 0;
    text-align: center;
    max-width: 540px;
    line-height: 1.4;
  }


  /* Apartado de perfil en la portada, inspirado en EquilibraX */
  .splash-profile-panel { width:max-content; max-width:100%; display:flex; align-items:center; gap:12px; margin:0 auto 16px; padding:8px 12px; border:1px solid rgba(56,189,248,.38); border-radius:999px; background:rgba(15,23,42,.78); box-shadow:0 8px 24px rgba(0,0,0,.2); }
  .splash-profile-avatar { position:relative; width:42px; height:42px; flex:0 0 42px; border-radius:50%; display:grid; place-items:center; font-size:1.65rem; background:radial-gradient(circle at 30% 25%,#334155,#0f172a); border:2px solid var(--pet-aura,#38bdf8); box-shadow:0 0 0 3px color-mix(in srgb,var(--pet-aura,#38bdf8) 18%,transparent),0 0 16px color-mix(in srgb,var(--pet-aura,#38bdf8) 35%,transparent); }
  .splash-profile-avatar:before{content:"";position:absolute;inset:-5px;border:2px solid var(--pet-aura,#38bdf8);border-radius:50%;animation:petAuraPulse 2.2s ease-out infinite;pointer-events:none}
  .splash-profile-avatar[data-crown="true"]:after { content:'👑'; position:absolute; left:50%; right:auto; top:-13px; transform:translateX(-50%); font-size:15px; filter:drop-shadow(0 2px 3px #000); }
  .splash-profile-main { min-width:0; text-align:left; }
  .splash-profile-greeting { color:#dbeafe; font-size:.9rem; font-weight:900; overflow-wrap:anywhere; }
  .splash-profile-edit { border:1px solid rgba(245,158,11,.48); border-radius:999px; padding:8px 12px; color:#fde68a; background:rgba(120,53,15,.25); font-weight:900; cursor:pointer; white-space:nowrap; font-size:.78rem; }
  .splash-profile-edit:hover { background:rgba(120,53,15,.42); }
  @media(max-width:600px) { .splash-profile-panel{gap:9px;padding:7px 10px;margin-bottom:13px}.splash-profile-avatar{width:36px;height:36px;flex-basis:36px;font-size:1.4rem}.splash-profile-greeting{font-size:.78rem}.splash-profile-edit{padding:7px 9px;font-size:.7rem} }

  .mode-cards-layout {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 14px;
    width: 100%;
    max-width: 940px;
  }
  .mode-row {
    display: grid;
    gap: 14px;
    width: 100%;
    justify-content: center;
  }
  .mode-row-top {
    grid-template-columns: repeat(3, minmax(210px, 260px));
  }
  .mode-row-bottom {
    grid-template-columns: repeat(3, minmax(210px, 260px));
  }

  .mode-card {
    position: relative;
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 18px;
    padding: 18px 14px;
    text-align: center;
    cursor: pointer;
    transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
  }
  .mode-card:hover, .mode-card:active {
    transform: translateY(-3px);
    border-color: var(--accent-cyan);
    box-shadow: 0 14px 30px rgba(56, 189, 248, 0.22);
  }
  .mode-card.mode-academy {
    border-color: rgba(16, 185, 129, 0.48);
    background: linear-gradient(160deg, rgba(6, 78, 59, 0.45) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-academy:hover {
    border-color: #34d399;
    box-shadow: 0 14px 30px rgba(16, 185, 129, 0.28);
  }
  .mode-card.mode-cifras {
    border-color: rgba(244, 63, 94, 0.52);
    background: linear-gradient(160deg, rgba(136, 19, 55, 0.48) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-cifras:hover {
    border-color: #fb7185;
    box-shadow: 0 14px 30px rgba(244, 63, 94, 0.32);
  }
  .mode-card.mode-variable {
    border-color: rgba(168, 85, 247, 0.45);
    background: linear-gradient(160deg, rgba(46, 16, 101, 0.55) 0%, rgba(23, 33, 56, 0.85) 100%);
  }
  .mode-card.mode-variable:hover {
    border-color: #c084fc;
    box-shadow: 0 14px 30px rgba(168, 85, 247, 0.3);
  }
  .mode-card.mode-formula {
    border-color: rgba(245, 158, 11, 0.52);
    background: linear-gradient(160deg, rgba(120, 53, 15, 0.45) 0%, rgba(23, 33, 56, 0.88) 100%);
  }
  .mode-card.mode-formula:hover {
    border-color: #fbbf24;
    box-shadow: 0 14px 30px rgba(245, 158, 11, 0.3);
  }

  .mode-card.mode-main {
    border: 2px solid #7dd3fc;
    background: linear-gradient(160deg, #1d4ed8 0%, #0369a1 100%);
    box-shadow: 0 0 26px rgba(56, 189, 248, 0.45);
  }
  .mode-card.mode-main p { color: #e0f2fe; }

  .new-pill {
    position: absolute;
    top: 10px;
    right: 10px;
    background: linear-gradient(135deg, #2563eb, #38bdf8);
    color: #fff;
    font-size: 0.62rem;
    font-weight: 900;
    padding: 2px 7px;
    border-radius: 999px;
    letter-spacing: 0.5px;
  }
  .mode-card.mode-main .new-pill {
    background: #facc15;
    color: #1e1b04;
  }
  .mode-card.mode-academy .new-pill {
    background: linear-gradient(135deg, #0284c7, #38bdf8);
  }
  .mode-card.mode-cifras .new-pill {
    background: linear-gradient(135deg, #e11d48, #f43f5e);
  }
  .mode-card.mode-variable .new-pill {
    background: linear-gradient(135deg, #9333ea, #c084fc);
  }
  .mode-card.mode-formula .new-pill {
    background: linear-gradient(135deg, #059669, #10b981);
  }

  .mode-progress-badge {
    display: inline-block;
    margin-top: 8px;
    padding: 3px 10px;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 800;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
  }
  .mode-progress-badge.completed {
    background: rgba(16, 185, 129, 0.18);
    border-color: rgba(52, 211, 153, 0.55);
    color: #6ee7b7;
  }
  .mode-progress-badge.cifras-badge {
    background: rgba(244, 63, 94, 0.16);
    border-color: rgba(251, 113, 133, 0.45);
    color: #fda4af;
  }

  .mode-card .icon { font-size: 2rem; margin-bottom: 8px; }
  .mode-card h3 { margin: 0 0 5px 0; font-size: 1.02rem; font-weight: 800; color: #fff; }
  .mode-card p { margin: 0; font-size: 0.78rem; color: var(--text-muted); line-height: 1.38; }

  .splash-phase-strip {
    margin-top: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 8px;
    max-width: 820px;
  }
  .splash-phase-label {
    font-size: 0.76rem;
    font-weight: 800;
    color: var(--text-muted);
    margin-right: 4px;
  }
  .phase-pill-btn {
    padding: 6px 12px;
    border-radius: 10px;
    font-size: 0.74rem;
    font-weight: 800;
    background: rgba(23, 33, 56, 0.85);
    border: 1px solid var(--border-subtle);
    color: #cbd5e1;
  }
  .phase-pill-btn.active {
    border-color: var(--accent-cyan);
    background: rgba(37, 99, 235, 0.32);
    color: #ffffff;
  }

  /* Barra Superior HUD */
  .hud-top {
    position: relative;
    z-index: 40;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 16px;
    padding-top: max(8px, env(safe-area-inset-top));
    background: var(--bg-panel);
    border-bottom: 1px solid var(--border-subtle);
    gap: 10px;
    flex-shrink: 0;
    transition: background 0.5s ease, border-color 0.5s ease;
  }

  .profile-avatar-btn { position:relative;width:42px;height:42px;border-radius:50%;border:2px solid var(--pet-aura,#38bdf8);background:radial-gradient(circle at 30% 25%,#334155,#111827);color:white;font-size:1.55rem;cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0;box-shadow:0 0 0 3px color-mix(in srgb,var(--pet-aura,#38bdf8) 18%,transparent),0 0 15px color-mix(in srgb,var(--pet-aura,#38bdf8) 40%,transparent);transition:.2s;z-index:0; }
  .profile-avatar-btn:before{content:"";position:absolute;inset:-5px;border:2px solid var(--pet-aura,#38bdf8);border-radius:50%;opacity:.65;animation:petAuraPulse 2.2s ease-out infinite;pointer-events:none}
  .profile-avatar-btn:after{content:"";position:absolute;inset:-2px;border-radius:50%;box-shadow:0 0 0 1px color-mix(in srgb,var(--pet-aura,#38bdf8) 55%,transparent);pointer-events:none}
  .profile-avatar-emoji{position:relative;z-index:1}
  .profile-avatar-btn[data-crown="true"] .profile-avatar-emoji:after{content:"👑";position:absolute;left:50%;right:auto;top:-15px;transform:translateX(-50%);font-size:13px;filter:drop-shadow(0 2px 3px #000)}
  .profile-avatar-btn:hover{transform:translateY(-1px) scale(1.05)}
  .profile-player-name{font-size:.82rem;font-weight:950;color:#f8fafc;max-width:90px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-right:2px}
  @keyframes petAuraPulse{0%{transform:scale(.88);opacity:.85}75%,100%{transform:scale(1.48);opacity:0}}
  @media(max-width:600px){.profile-player-name{font-size:.72rem;max-width:64px}.profile-avatar-btn{width:38px;height:38px;flex-basis:38px}}
  .profile-modal { position:fixed; inset:0; z-index:9999; display:none; align-items:center; justify-content:center; padding:18px; background:rgba(2,6,23,.88); backdrop-filter:blur(8px); }
  .profile-modal.show { display:flex; }
  .profile-card { width:min(440px,100%); max-height:90dvh; overflow:auto; background:linear-gradient(145deg,#172554,#111827 70%); border:1px solid rgba(125,211,252,.45); border-radius:22px; padding:24px; color:#f8fafc; box-shadow:0 24px 80px rgba(0,0,0,.6); text-align:center; }
  .profile-card h2 { margin:0 0 8px; font-size:1.45rem; }
  .profile-game-intro{margin:12px 0 16px;padding:12px 15px;border:1px solid rgba(56,189,248,.28);border-radius:14px;background:rgba(15,23,42,.48);text-align:center}
  .profile-game-intro-title{font-size:.9rem;font-weight:900;color:#eaf4ff;margin-bottom:4px}
  .profile-game-intro p{margin:0;color:#aebed2;font-size:.79rem;line-height:1.45;text-align:center}

  .profile-card p { color:#cbd5e1; margin:0 0 16px; font-size:.9rem; }
  .profile-name-input { width:100%; box-sizing:border-box; border:1px solid #475569; border-radius:12px; padding:12px; background:#0f172a; color:white; font-size:1rem; margin:5px 0 16px; }
   .avatar-options { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px; margin:8px 0 18px; }
  .avatar-choice { display:flex; flex-direction:column; align-items:center; justify-content:center; gap:3px; min-height:82px; padding:8px 4px; }
  .avatar-animal-emoji { font-size:1.9rem; line-height:1.15; }
  .avatar-animal-name { font-size:.76rem; font-weight:800; color:#cbd5e1; line-height:1.2; }
  .avatar-choice { border:1px solid #475569; background:#1e293b; border-radius:12px; min-height:48px; font-size:1.65rem; cursor:pointer; }
  .avatar-choice.selected { border:2px solid #38bdf8; background:#164e63; }
  .profile-actions { display:flex; gap:10px; justify-content:center; }
  .profile-actions button { flex:1; padding:11px 14px; border-radius:12px; font-weight:800; cursor:pointer; }
  .profile-save { background:linear-gradient(90deg,#0891b2,#2563eb); color:white; border:0; }
  .profile-cancel { background:#334155; color:#e2e8f0; border:1px solid #64748b; }
  .profile-evolution { color:#fde68a; font-size:.78rem; font-weight:800; margin:0 0 12px; }
  @media(max-width:600px) { .profile-game-intro{padding:10px 12px;margin:10px 0 13px}.profile-game-intro p{font-size:.76rem} .profile-avatar-btn{width:34px;height:34px;font-size:1.25rem}.avatar-options{grid-template-columns:repeat(4,minmax(0,1fr))}.profile-card{padding:20px 16px} }

  /* Ficha de perfil ampliada, inspirada en la composición de EquilibraX */
  .pet-profile-modal{position:fixed;inset:0;z-index:10000;display:none;align-items:center;justify-content:center;padding:14px;background:rgba(2,6,23,.9);backdrop-filter:blur(9px)}
  .pet-profile-modal.show{display:flex}
  .pet-profile-card{width:min(1180px,100%);max-height:93dvh;overflow:auto;background:linear-gradient(150deg,#172238 0%,#101827 62%,#09111f 100%);border:1px solid rgba(56,189,248,.48);border-radius:27px;padding:21px;color:#f8fafc;box-shadow:0 25px 85px rgba(0,0,0,.68)}
  .pet-profile-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:8px}.pet-profile-head h2{margin:0;font-size:1.45rem;font-weight:900}.pet-profile-close{background:#263449;border:1px solid #52647d;padding:9px 13px;border-radius:12px}
  .pet-profile-intro{margin:0 0 14px;color:#bdcbe0;font-size:.86rem;line-height:1.45}
  .pet-profile-grid{display:grid;grid-template-columns:minmax(330px,.82fr) minmax(0,1.18fr);gap:18px;align-items:stretch}
  .pet-profile-left,.pet-profile-right{background:rgba(7,14,29,.55);border:1px solid rgba(148,163,184,.22);border-radius:19px;padding:15px;min-width:0}
  .pet-preview{min-height:150px;display:flex;flex-direction:row;align-items:center;justify-content:center;gap:20px;border-radius:17px;background:rgba(15,23,42,.78);border:1px solid rgba(148,163,184,.2);margin-bottom:11px;padding:12px}
  .pet-avatar-aura-wrap{position:relative;flex:0 0 112px;width:112px;height:112px;display:grid;place-items:center;margin:2px;border-radius:50%;--pet-profile-aura:#38bdf8}
  .pet-avatar-aura-wrap::before,.pet-avatar-aura-wrap::after{content:"";position:absolute;inset:5px;border-radius:50%;pointer-events:none}
  .pet-avatar-aura-wrap::before{border:3px solid var(--pet-profile-aura);box-shadow:0 0 9px var(--pet-profile-aura),0 0 20px color-mix(in srgb,var(--pet-profile-aura) 65%,transparent),inset 0 0 12px color-mix(in srgb,var(--pet-profile-aura) 35%,transparent)}
  .pet-avatar-aura-wrap::after{inset:-1px;border:1px solid color-mix(in srgb,var(--pet-profile-aura) 55%,transparent);box-shadow:0 0 24px color-mix(in srgb,var(--pet-profile-aura) 28%,transparent)}
  .pet-preview-avatar{position:relative;z-index:1;font-size:4.45rem;line-height:1.2;filter:drop-shadow(0 5px 12px rgba(56,189,248,.2))}
  .pet-preview-avatar[data-stage="2"]{filter:drop-shadow(0 0 13px rgba(167,139,250,.8))}.pet-preview-avatar[data-stage="3"]{filter:drop-shadow(0 0 17px rgba(251,191,36,.95))}
  .pet-master-crown{position:absolute;z-index:3;top:-13px;left:50%;right:auto;font-size:1.9rem;line-height:1;filter:drop-shadow(0 2px 5px #000);display:none;transform:translateX(-50%);transform-origin:center bottom}.pet-avatar-aura-wrap.is-master .pet-master-crown{display:block}
  .pet-preview-name{font-size:1.35rem;font-weight:950}.pet-preview-rank{color:#fcd34d;font-size:.8rem;font-weight:850;margin-top:3px}
  .pet-profile-edit-btn,.pet-profile-reset-btn{width:100%;padding:11px 12px;border-radius:13px;font-weight:900;cursor:pointer}.pet-profile-edit-btn{background:linear-gradient(100deg,#2563eb,#7c3aed);border:1px solid #60a5fa;color:white;font-size:1rem}
  .pet-evolution-box{margin-top:11px;padding:14px 15px;border:1px solid #eab308;border-radius:17px;background:linear-gradient(115deg,rgba(120,83,10,.32),rgba(88,58,8,.2));font-size:.82rem;line-height:1.4;color:#fef3c7;min-height:80px}
  .pet-master-info{margin-top:9px;padding:13px 15px;border:1px solid rgba(100,116,139,.34);border-radius:16px;background:rgba(30,41,59,.55);font-size:.82rem;line-height:1.45;color:#94a3b8;text-align:left;min-height:64px}
  .pet-master-info.is-unlocked{border-color:rgba(250,204,21,.85);background:linear-gradient(120deg,rgba(161,98,7,.38),rgba(120,53,15,.22));color:#fef3c7;box-shadow:0 0 18px rgba(250,204,21,.12)}
  .pet-profile-reset-btn{background:rgba(127,29,29,.25);border:1px solid rgba(248,113,113,.58);color:#fecaca;margin-top:0;width:auto;min-width:220px;white-space:nowrap}
  .pet-profile-right h3{margin:0 0 4px;font-size:1.13rem;font-weight:950}.pet-learning-intro{margin:0 0 13px;color:#aab8ca;font-size:.82rem}
  .pet-level-progress{padding:12px 13px 11px;border-radius:15px;background:rgba(30,41,59,.82);margin-bottom:10px}
  .pet-level-progress-top{display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:900;font-size:.9rem}.pet-level-progress-top span:last-child{color:#cbd5e1;font-size:.82rem;white-space:nowrap}
  .pet-level-progress .pet-course-bar{height:8px;margin-top:9px}
  .pet-course-row{margin:9px 0;padding:10px 11px;border-radius:15px;background:rgba(30,41,59,.78)}
  .pet-course-top,.pet-course-bottom{display:flex;justify-content:space-between;gap:8px;align-items:center}.pet-course-name{font-size:.87rem;font-weight:900;color:#f1f5f9}.pet-course-value{font-size:.8rem;font-weight:900;color:#cbd5e1;white-space:nowrap}
  .pet-course-bar{height:7px;border-radius:99px;background:rgba(148,163,184,.2);overflow:hidden;margin-top:7px}.pet-course-bar span{display:block;height:100%;border-radius:inherit;background:linear-gradient(90deg,#38bdf8,#34d399)}
  .pet-course-note{display:flex;justify-content:space-between;gap:8px;font-size:.72rem;color:#aab8ca;margin-top:5px}.pet-course-note strong{color:#7dd3fc;font-weight:800;text-align:right}
  .pet-stat-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin-top:12px}.pet-stat{padding:8px 6px;border-radius:11px;text-align:center;background:rgba(15,23,42,.62);border:1px solid rgba(148,163,184,.16)}.pet-stat strong{display:block;font-size:1rem;color:#f8fafc}.pet-stat span{display:block;font-size:.66rem;color:#aab8ca;margin-top:2px}
  .pet-profile-footer{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:13px;padding-top:12px;border-top:1px solid rgba(148,163,184,.2)}.pet-reset-hint{font-size:.72rem;color:#94a3b8;line-height:1.35}
  .pet-reset-confirm{position:fixed;inset:0;z-index:10002;display:none;align-items:center;justify-content:center;padding:16px;background:rgba(2,6,23,.9)}.pet-reset-confirm.show{display:flex}.pet-reset-dialog{width:min(390px,100%);padding:20px;border-radius:18px;background:#111827;border:1px solid rgba(248,113,113,.55);box-shadow:0 20px 60px #0009}.pet-reset-dialog h3{margin:0 0 8px}.pet-reset-dialog p{font-size:.84rem;color:#cbd5e1;line-height:1.45}.pet-reset-dialog-actions{display:flex;gap:9px}.pet-reset-dialog-actions button{flex:1;padding:10px;border-radius:10px}.pet-reset-cancel{background:#334155;border:1px solid #64748b}.pet-reset-confirm-btn{background:#991b1b;border:1px solid #f87171;color:#fff}
  @media(max-width:760px){.pet-profile-card{padding:14px}.pet-profile-grid{grid-template-columns:1fr}.pet-profile-footer{align-items:stretch;flex-direction:column}.pet-profile-reset-btn{width:100%;min-width:0}}
  @media(max-width:430px){.pet-preview{gap:12px}.pet-avatar-aura-wrap{flex-basis:90px;width:90px;height:90px}.pet-preview-avatar{font-size:3.6rem}.pet-preview-name{font-size:1.1rem}.pet-course-note{flex-direction:column}.pet-course-note strong{text-align:left}}


  .player-profile { display: flex; align-items: center; gap: 8px; }

  .level-badge {
    position: relative;
    background: linear-gradient(135deg, #1d4ed8, #6d28d9);
    border: 1.5px solid #a5b4fc;
    border-radius: 11px;
    padding: 4px 11px;
    font-weight: 800;
    font-size: 0.78rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    line-height: 1.1;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.32);
    cursor: help;
  }
  .level-tooltip-popup {
    position: absolute;
    top: calc(100% + 9px);
    left: 0;
    background: rgba(10, 15, 28, 0.98);
    border: 1.5px solid rgba(56, 189, 248, 0.55);
    color: #e0f2fe;
    padding: 8px 13px;
    border-radius: 11px;
    font-size: 0.76rem;
    font-weight: 700;
    white-space: nowrap;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.72);
    opacity: 0;
    visibility: hidden;
    transform: translateY(-4px);
    transition: opacity 0.16s ease, transform 0.16s ease, visibility 0.16s ease;
    z-index: 220;
    pointer-events: none;
  }
  .level-tooltip-popup::before {
    content: "";
    position: absolute;
    top: -6px;
    left: 18px;
    width: 10px;
    height: 10px;
    background: rgba(10, 15, 28, 0.98);
    border-left: 1.5px solid rgba(56, 189, 248, 0.55);
    border-top: 1.5px solid rgba(56, 189, 248, 0.55);
    transform: rotate(45deg);
  }
  .level-badge:hover .level-tooltip-popup,
  .level-badge:focus-within .level-tooltip-popup,
  .level-badge.show-popup .level-tooltip-popup {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
  }
  .level-rank-tag {
    font-size: 0.62rem;
    font-weight: 800;
    color: #fde047;
    letter-spacing: 0.3px;
    margin-top: 1px;
  }

  .xp-box { display: flex; flex-direction: column; gap: 3px; min-width: 96px; }
  .xp-labels { display: flex; justify-content: space-between; font-size: 0.68rem; font-weight: 700; color: var(--text-muted); }
  .xp-bar-bg { width: 100%; height: 6px; background: #1e293b; border-radius: 999px; overflow: hidden; }
  .xp-bar-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #38bdf8, #fbbf24); border-radius: 999px; transition: width 0.35s ease; }

  .streak-pill {
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(251, 191, 36, 0.35);
    color: #fbbf24;
    padding: 5px 9px;
    border-radius: 9px;
    font-size: 0.78rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 3px;
  }

  .timer-pill {
    width: 74px;
    min-width: 74px;
    max-width: 74px;
    flex-shrink: 0;
    box-sizing: border-box;
    justify-content: center;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.42);
    color: #7dd3fc;
    padding: 5px 6px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 800;
    font-family: 'JetBrains Mono', monospace;
    font-variant-numeric: tabular-nums;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: background-color 0.25s ease, border-color 0.25s ease, color 0.25s ease;
  }
  .timer-pill #timer-val {
    display: inline-block;
    width: 3ch;
    text-align: right;
  }
  .timer-pill.warn {
    background: rgba(245, 158, 11, 0.2);
    border-color: #fbbf24;
    color: #fde047;
  }
  .timer-pill.danger {
    background: rgba(244, 63, 94, 0.22);
    border-color: #fb7185;
    color: #fda4af;
  }
  .timer-pill.surprise-mode {
    background: linear-gradient(135deg, rgba(217, 119, 6, 0.35), rgba(225, 29, 72, 0.38));
    border-color: #fbbf24;
    color: #fde047;
    box-shadow: 0 0 16px rgba(251, 191, 36, 0.48);
  }
  .surprise-banner-hud {
    background: linear-gradient(135deg, #d97706, #e11d48);
    border: 1px solid #fef08a;
    color: #ffffff;
    padding: 4px 10px;
    border-radius: 9px;
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 0.3px;
    display: none;
    align-items: center;
    gap: 4px;
    white-space: nowrap;
    box-shadow: 0 4px 14px rgba(225, 29, 72, 0.45);
  }
  .learn-pill {
    background: rgba(16, 185, 129, 0.15);
    border: 1px solid rgba(52, 211, 153, 0.42);
    color: #6ee7b7;
    padding: 5px 10px;
    border-radius: 9px;
    font-size: 0.75rem;
    font-weight: 800;
    display: none;
    align-items: center;
    gap: 4px;
    white-space: nowrap;
  }
  .mode-badge-hud {
    display: none !important;
  }

  .toolbar { display: flex; align-items: center; gap: 6px; }
  button {
    background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    color: #e2e8f0;
    border: 1px solid #334155;
    padding: 7px 10px;
    border-radius: 10px;
    cursor: pointer;
    font-weight: 700;
    font-size: 0.78rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    transition: all 0.14s ease;
    white-space: nowrap;
  }
  button:hover:not(:disabled), button:active:not(:disabled) { border-color: var(--accent-cyan); color: #ffffff; }
  button:disabled { opacity: 0.32; cursor: not-allowed; }
  .btn-hint { background: linear-gradient(135deg, #b45309 0%, #d97706 100%); border-color: #fbbf24; color: #fff; }
  .btn-hint:hover:not(:disabled) { border-color: #fef08a; color: #fff; }
  .btn-surrender { background: linear-gradient(135deg, #be123c 0%, #e11d48 100%); border-color: #fda4af; color: #fff; }
  .btn-surrender:hover:not(:disabled) { border-color: #ffe4e6; color: #fff; }
  .btn-cifras-submit { background: linear-gradient(135deg, #059669 0%, #10b981 100%); border-color: #6ee7b7; color: #fff; }
  .btn-cifras-submit:hover:not(:disabled) { border-color: #d1fae5; color: #fff; }
  .btn-primary { background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%); border-color: #60a5fa; color: #fff; }
  .btn-continue {
    width: 100%; justify-content: center; padding: 12px 18px; font-size: 0.98rem;
    border-radius: 14px; background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border-color: #6ee7b7; color: #ffffff;
  }
  .btn-secondary-modal {
    width: 100%;
    justify-content: center;
    padding: 10px 16px;
    font-size: 0.9rem;
    border-radius: 13px;
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.35);
    color: #e2e8f0;
  }
  .btn-secondary-modal:hover {
    border-color: var(--accent-cyan);
    color: #ffffff;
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

  /* Cuenta atrás visual últimos 10 segundos (estilo EquilibraX) */
  @keyframes countdownPulse {
    0% { transform: translate(-50%, -50%) scale(0.72); opacity: 0.92; }
    65% { transform: translate(-50%, -50%) scale(1.06); opacity: 0.42; }
    100% { transform: translate(-50%, -50%) scale(1.18); opacity: 0; }
  }
  .final-countdown-overlay {
    position: absolute;
    top: 44%;
    left: 50%;
    transform: translate(-50%, -50%);
    pointer-events: none;
    z-index: 19;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  .final-countdown-overlay.active {
    display: flex;
  }
  .final-countdown-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(4.8rem, 15vw, 8.2rem);
    font-weight: 900;
    line-height: 1;
    color: rgba(251, 113, 133, 0.28);
    text-shadow: 0 0 28px rgba(244, 63, 94, 0.35);
    user-select: none;
  }
  .final-countdown-num.tick-anim {
    animation: countdownPulse 0.85s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  }
  .final-countdown-sub {
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    color: rgba(253, 164, 175, 0.8);
    background: rgba(136, 19, 55, 0.35);
    border: 1px solid rgba(251, 113, 133, 0.38);
    padding: 2px 10px;
    border-radius: 999px;
    margin-top: -6px;
  }
  .timer-pill.critical-pulse {
    animation: timerPillShake 0.45s ease-in-out infinite alternate;
    box-shadow: 0 0 16px rgba(244, 63, 94, 0.65);
  }
  @keyframes timerPillShake {
    from { transform: scale(1); }
    to { transform: scale(1.07); }
  }

  .target-board-center {
    position: absolute;
    top: clamp(6px, 1.2dvh, 12px);
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(6, 9, 19, 0.95);
    padding: 6px 18px;
    border-radius: 15px;
    border: 1.5px solid rgba(56, 189, 248, 0.48);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.6), 0 0 18px rgba(56, 189, 248, 0.16);
    z-index: 22;
    white-space: nowrap;
    transition: border-color 0.5s ease, box-shadow 0.5s ease;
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

  .status-pill {
    position: absolute;
    top: clamp(48px, 7.4dvh, 58px);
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
    top: clamp(80px, 12.5dvh, 92px);
    left: 50%;
    transform: translateX(-50%);
    background: rgba(15, 23, 42, 0.96);
    border: 1px solid rgba(56, 189, 248, 0.45);
    color: #f8fafc;
    padding: 7px 16px;
    border-radius: 12px;
    font-size: 0.84rem;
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
    font-size: 0.92rem;
    padding: 9px 18px;
    box-shadow: 0 14px 32px rgba(16, 185, 129, 0.35);
  }
  .floating-toast.penalty {
    background: linear-gradient(135deg, rgba(136, 19, 55, 0.97) 0%, rgba(15, 23, 42, 0.97) 100%);
    border: 2px solid #fb7185;
    color: #fecdd3;
  }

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

  /* Barra de estado para MAKE ??? */
  .cifras-status-bar {
    display: none;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    width: 100%;
    max-width: 520px;
    background: linear-gradient(135deg, rgba(136, 19, 55, 0.42) 0%, rgba(15, 23, 42, 0.92) 100%);
    border: 1.5px solid rgba(251, 113, 133, 0.5);
    border-radius: 14px;
    padding: 8px 13px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    font-weight: 800;
  }
  .cifras-status-bar.visible { display: flex; }

  /* Tarjeta de guía en Academia Guiada */
  .academy-coach-card {
    display: none;
    flex-direction: column;
    gap: 6px;
    width: 100%;
    max-width: 560px;
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.42) 0%, rgba(15, 23, 42, 0.92) 100%);
    border: 1.5px solid rgba(52, 211, 153, 0.55);
    border-radius: 15px;
    padding: 10px 14px;
    box-shadow: 0 8px 22px rgba(16, 185, 129, 0.14);
  }
  .academy-coach-card.visible { display: flex; }

  .academy-top-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
  }
  .academy-lesson-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 900;
    color: #6ee7b7;
    background: rgba(16, 185, 129, 0.18);
    border: 1px solid rgba(52, 211, 153, 0.45);
    padding: 2px 9px;
    border-radius: 999px;
  }
  .academy-lesson-title {
    font-size: 0.84rem;
    font-weight: 800;
    color: #ffffff;
  }
  .academy-coach-text {
    font-size: 0.78rem;
    color: #d1fae5;
    line-height: 1.38;
  }
  .academy-step-hint {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 800;
    color: #fde047;
    background: rgba(245, 158, 11, 0.14);
    border: 1px dashed rgba(251, 191, 36, 0.5);
    padding: 5px 10px;
    border-radius: 9px;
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

  /* Rejilla de 2 líneas (2x2 para 4 fichas, 3x2 para 6 fichas) */
  .tiles-row {
    display: grid;
    grid-template-columns: repeat(2, auto);
    align-items: center;
    justify-items: center;
    justify-content: center;
    gap: clamp(10px, 1.8dvh, 14px) clamp(16px, 3.2vw, 26px);
    min-height: clamp(82px, 14dvh, 104px);
    position: relative;
  }
  .tiles-row.grid-6 {
    grid-template-columns: repeat(3, auto);
    gap: clamp(8px, 1.4dvh, 12px) clamp(12px, 2.4vw, 20px);
  }
  .tiles-row.single-center {
    grid-template-columns: auto;
  }

  .tile-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.2s ease, filter 0.2s ease;
  }

  .tile-wrap.used-off {
    opacity: 0.28;
    filter: grayscale(0.88);
    transform: scale(0.92);
  }
  .tile-wrap.used-off .num-tile {
    box-shadow: none !important;
    cursor: default;
  }
  .tile-wrap.used-off .num-tile:hover {
    transform: none;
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
  .tile-tag.used-tag {
    border-color: rgba(148, 163, 184, 0.22);
    color: #64748b;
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

  button.num-tile { padding: 0; }
  button.tile-merged:hover:not(:disabled) { color: #1e1b04; }
  button:focus-visible { outline: 3px solid #ffffff; outline-offset: 3px; }
  .victory-modal { max-height: 100%; overflow-y: auto; }
  .victory-strategy { display: none; text-align: left; font-size: 0.86rem; line-height: 1.45; color: #e0f2fe; background: rgba(56,189,248,0.12); border: 1px solid rgba(56,189,248,0.4); border-radius: 12px; padding: 10px 12px; margin-bottom: 10px; }
  .custom-card { max-height: 92dvh; overflow-y: auto; }
  .review-list { max-height: 30dvh; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; margin-top: 12px; }
  .review-row { display: flex; align-items: center; gap: 8px; padding: 8px 10px; border: 1px solid #334155; border-radius: 12px; }
  .review-info { flex: 1; font-family: 'JetBrains Mono', monospace; font-weight: 800; }
  .review-info small { display: block; color: #94a3b8; font-weight: 600; }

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

  .num-tile:hover { transform: translateY(-4px) scale(1.06); z-index: 30; }
  .num-tile:active { transform: scale(0.96); }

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
    border-radius: 50% 50% 46% 46% !important;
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
  .tile-neg:hover { animation: none; transform: translateY(-5px) scale(1.07); }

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

  /* =========================================================
     PANEL DE ESCRITURA DIRECTA (MODO EXPRESIÓN)
     ========================================================= */
  .formula-box {
    display: none;
    flex-direction: column;
    align-items: center;
    gap: 10px;
    width: 100%;
    max-width: 560px;
  }
  .formula-box.visible { display: flex; }

  .variable-input-switch {
    display: none;
    align-items: center;
    justify-content: center;
    gap: 5px;
    padding: 5px;
    border: 1px solid rgba(168,85,247,.55);
    border-radius: 15px;
    background: rgba(15,23,42,.92);
    width: fit-content;
    max-width: 100%;
  }
  .variable-input-switch.visible { display: flex; }
  .variable-input-tab {
    min-height: 38px;
    padding: 7px 13px;
    border: 1px solid transparent;
    border-radius: 11px;
    background: transparent;
    color: #aab8ca;
    font-size: .82rem;
    font-weight: 900;
  }
  .variable-input-tab.active {
    color: #fff;
    border-color: #c084fc;
    background: linear-gradient(135deg,#9333ea,#a855f7);
    box-shadow: 0 4px 14px rgba(168,85,247,.32);
  }
  @media(max-width:520px) {
    .variable-input-tab { padding: 7px 10px; font-size: .75rem; }
  }

  .formula-input-row {
    display: flex;
    align-items: center;
    gap: 8px;
    width: 100%;
  }
  .formula-input {
    flex: 1;
    min-width: 0;
    background: rgba(6, 9, 19, 0.92);
    border: 2px solid rgba(251, 191, 36, 0.55);
    border-radius: 14px;
    padding: 11px 14px;
    font-family: 'JetBrains Mono', monospace;
    font-size: clamp(1.05rem, 2.5dvh, 1.32rem);
    font-weight: 900;
    color: #ffffff;
    letter-spacing: 0.6px;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
  }
  .formula-input::placeholder {
    color: #64748b;
    font-weight: 700;
    font-size: 0.92rem;
  }
  .formula-input:focus {
    border-color: #fbbf24;
    box-shadow: 0 0 22px rgba(251, 191, 36, 0.28);
  }
  .formula-input.valid-ready {
    border-color: #34d399;
    box-shadow: 0 0 22px rgba(52, 211, 153, 0.32);
  }
  .formula-input.invalid-warn {
    border-color: #f43f5e;
    box-shadow: 0 0 20px rgba(244, 63, 94, 0.3);
  }

  .formula-live-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    width: 100%;
    padding: 6px 12px;
    border-radius: 11px;
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.2);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    font-weight: 800;
  }
  .formula-eval-val { color: #38bdf8; }
  .formula-eval-val.match { color: #34d399; }
  .formula-eval-val.err { color: #fda4af; }

  .formula-keypad {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 6px;
    width: 100%;
  }
  .fkey-btn {
    min-width: 42px;
    height: 38px;
    padding: 0 11px;
    border-radius: 10px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.02rem;
    font-weight: 900;
  }
  .btn-check-formula {
    padding: 0 16px;
    height: 46px;
    border-radius: 14px;
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    border-color: #6ee7b7;
    color: #ffffff;
    font-size: 0.88rem;
    font-weight: 900;
  }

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

  .notebook-panel {
    width: 265px;
    background: rgba(10, 15, 28, 0.94);
    border-left: 1px solid var(--border-subtle);
    display: flex;
    flex-direction: column;
    z-index: 25;
    transition: transform 0.25s ease;
  }
  .notebook-header {
    padding: 12px 14px; font-size: 0.76rem; font-weight: 800; color: var(--text-muted);
    text-transform: uppercase; letter-spacing: 0.8px; border-bottom: 1px solid var(--border-subtle);
    display: flex; justify-content: space-between; align-items: center;
  }
  .notebook-list { flex: 1; overflow-y: auto; padding: 10px; display: flex; flex-direction: column; gap: 7px; }
  .log-item { background: rgba(30, 41, 59, 0.5); border: 1px solid rgba(148, 163, 184, 0.14); border-radius: 10px; padding: 7px 11px; }
  .log-item.active { border-color: rgba(56, 189, 248, 0.5); background: rgba(30, 41, 59, 0.88); }
  .log-item.win-step { border-color: rgba(52, 211, 153, 0.65); background: linear-gradient(135deg, rgba(6, 78, 59, 0.42), rgba(15, 23, 42, 0.9)); }
  .log-item.surrender-step { border-color: rgba(251, 113, 133, 0.55); background: rgba(136, 19, 55, 0.24); }
  .log-meta { font-size: 0.7rem; color: var(--text-muted); margin-bottom: 2px; font-weight: 600; line-height: 1.3; }
  .log-math { font-family: 'JetBrains Mono', monospace; font-size: 0.9rem; font-weight: 800; color: #fff; line-height: 1.4; }
  .log-formula { font-family: 'JetBrains Mono', monospace; font-size: 0.74rem; color: #93c5fd; margin-top: 2px; }

  .levelup-inline-note{margin:8px auto 0;padding:8px 12px;border:1px solid rgba(250,204,21,.55);border-radius:11px;background:rgba(120,83,10,.22);color:#fde68a;font-size:.84rem;font-weight:900;text-align:center;max-width:100%}
  .victory-overlay {
    position: absolute; inset: 0; background: rgba(6, 9, 19, 0.95);
    backdrop-filter: blur(8px);
    display: none; align-items: center; justify-content: center; z-index: 100; padding: 16px;
  }
  .victory-modal {
    margin: auto;
    flex-shrink: 0;
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1.5px solid rgba(52, 211, 153, 0.5); border-radius: 22px;
    padding: 24px 28px; text-align: center; max-width: 420px; width: 100%;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
  }
  .stars-row { font-size: 2.2rem; letter-spacing: 5px; margin-bottom: 8px; }
  .victory-title { font-size: 0.8rem; color: #94a3b8; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }
  .victory-sol { font-family: 'JetBrains Mono', monospace; font-size: 1.55rem; font-weight: 900; color: #34d399; margin: 6px 0 6px 0; line-height: 1.35; word-break: break-word; }
  .victory-expr { font-family: 'JetBrains Mono', monospace; font-size: 0.82rem; color: #7dd3fc; margin-bottom: 10px; }
  .victory-stats { display: flex; justify-content: center; gap: 18px; margin: 12px 0 18px 0; font-size: 0.84rem; color: var(--text-muted); }
  .victory-stats strong { font-family: 'JetBrains Mono', monospace; font-size: 1.02rem; font-weight: 900; color: #fbbf24; }

  /* Anuncio espectacular de Subida de Nivel y Fin de Modo */
  .levelup-overlay {
    position: fixed;
    inset: 0;
    background: rgba(4, 7, 16, 0.84);
    backdrop-filter: blur(8px);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 260;
    padding: 18px;
  }
  .levelup-overlay.show {
    display: flex;
    animation: fadeInBg 0.25s ease-out;
  }
  @keyframes fadeInBg {
    from { opacity: 0; }
    to { opacity: 1; }
  }
  @keyframes popLevelBanner {
    0% { transform: scale(0.76) translateY(22px); opacity: 0; }
    65% { transform: scale(1.04) translateY(-4px); opacity: 1; }
    100% { transform: scale(1) translateY(0); opacity: 1; }
  }
  .levelup-card {
    position: relative;
    background: radial-gradient(circle at 50% 0%, rgba(251, 191, 36, 0.24) 0%, rgba(30, 27, 75, 0.96) 52%, #090e1c 100%);
    border: 2px solid #fbbf24;
    border-radius: 26px;
    padding: 28px 26px 24px 26px;
    text-align: center;
    max-width: 420px;
    width: 100%;
    box-shadow: 0 26px 70px rgba(0, 0, 0, 0.82), 0 0 42px rgba(251, 191, 36, 0.35);
    animation: popLevelBanner 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }
  .levelup-ribbon {
    display: inline-block;
    background: linear-gradient(135deg, #f59e0b, #eab308);
    color: #1e1b04;
    font-size: 0.72rem;
    font-weight: 900;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 999px;
    box-shadow: 0 4px 14px rgba(245, 158, 11, 0.45);
    margin-bottom: 12px;
  }
  .levelup-number {
    font-size: 2.6rem;
    font-weight: 900;
    line-height: 1.05;
    margin: 2px 0 6px 0;
    background: linear-gradient(90deg, #ffffff 0%, #fde047 50%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .levelup-rank-pill {
    display: inline-block;
    background: rgba(56, 189, 248, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.48);
    color: #bae6fd;
    font-size: 0.96rem;
    font-weight: 800;
    padding: 5px 16px;
    border-radius: 12px;
    margin-bottom: 14px;
  }
  .levelup-skill-box {
    background: rgba(6, 9, 19, 0.85);
    border: 1px solid rgba(52, 211, 153, 0.45);
    border-radius: 14px;
    padding: 12px 14px;
    margin-bottom: 18px;
  }
  .levelup-skill-title {
    font-size: 0.7rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #34d399;
    margin-bottom: 4px;
  }
  .levelup-skill-desc {
    font-size: 0.95rem;
    font-weight: 700;
    color: #f8fafc;
  }
  .mode-completed-actions {
    display: flex;
    flex-direction: column;
    gap: 9px;
    margin-top: 14px;
  }

  /* Modal Constructor de Mano Propia */
  .custom-modal {
    position: fixed;
    inset: 0;
    background: rgba(5, 8, 17, 0.85);
    backdrop-filter: blur(8px);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 250;
    padding: 16px;
  }
  .custom-card {
    background: linear-gradient(160deg, #131e38 0%, #090e1c 100%);
    border: 1px solid rgba(56, 189, 248, 0.45);
    border-radius: 22px;
    padding: 22px;
    width: 450px;
    max-width: 100%;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.7);
  }
  .custom-grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin: 12px 0;
  }
  .custom-num-input {
    width: 100%;
    background: #060913;
    border: 2px solid #334155;
    border-radius: 12px;
    padding: 10px 6px;
    color: #fff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.25rem;
    font-weight: 900;
    text-align: center;
    outline: none;
  }
  .custom-num-input:focus {
    border-color: var(--accent-cyan);
  }
  .custom-preview-box {
    margin: 12px 0;
    padding: 10px;
    border-radius: 12px;
    background: rgba(6, 9, 19, 0.9);
    border: 1px solid rgba(56, 189, 248, 0.3);
    text-align: center;
  }
  .custom-preview-eq {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.2rem;
    font-weight: 800;
    color: #38bdf8;
  }
  .custom-preview-status {
    font-size: 0.78rem;
    margin-top: 4px;
    font-weight: 700;
  }

  .notebook-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(4, 7, 16, 0.58);
    backdrop-filter: blur(2px);
    z-index: 230;
  }
  .notebook-backdrop.open {
    display: block;
  }

  @media (max-width: 900px) {
    #splash-screen { justify-content: flex-start; padding: 16px 14px 28px 14px; }
    .mode-cards-layout { max-width: 370px; gap: 10px; }
    .mode-row-top, .mode-row-bottom { grid-template-columns: 1fr; gap: 10px; }
    .mode-card { display: flex; align-items: center; text-align: left; gap: 14px; padding: 13px 16px; }
    .mode-card .icon { font-size: 1.8rem; margin-bottom: 0; flex-shrink: 0; }
    .app-logo-badge { width: 62px; height: 62px; font-size: 1.8rem; margin: 4px auto 8px auto; flex-shrink: 0; }
    .app-title { font-size: 1.85rem; line-height: 1.15; text-align: center; }
    .app-subtitle { font-size: 0.84rem; margin: 6px auto 14px auto; padding: 0 6px; }

    .hud-top { flex-wrap: wrap; padding: 5px 8px; gap: 5px; }
    .player-profile { width: 100%; justify-content: space-between; gap: 5px; flex-wrap: nowrap; }
    .player-profile #btn-home { padding: 5px 8px; font-size: 0.82rem; flex-shrink: 0; }
    .level-badge { padding: 3px 8px; border-radius: 9px; flex-shrink: 0; }
    .level-rank-tag { font-size: 0.58rem; }
    .xp-box { flex: 1; min-width: 52px; max-width: 115px; }
    .xp-labels { font-size: 0.62rem; }
    .timer-pill { width: 64px; min-width: 64px; max-width: 64px; padding: 4px 5px; font-size: 0.74rem; }
    .streak-pill { padding: 4px 7px; font-size: 0.72rem; flex-shrink: 0; }
    .learn-pill { padding: 4px 7px; font-size: 0.68rem; flex-shrink: 0; }
    .surprise-banner-hud { padding: 3px 7px; font-size: 0.64rem; flex-shrink: 0; }
    .level-tooltip-popup { white-space: normal; max-width: 240px; font-size: 0.7rem; }

    .toolbar { width: 100%; justify-content: space-between; gap: 5px; padding-top: 1px; }
    .toolbar button { flex: 1; padding: 6px 6px; font-size: 0.82rem; min-width: 0; }
    .btn-text-hide { display: none; }
    #btn-notebook-toggle { display: flex; }

    .stage {
      padding: 6px 10px 10px 10px;
      justify-content: flex-start;
    }
    .target-board-center {
      position: relative;
      top: 0;
      left: 0;
      transform: none;
      margin: 2px auto 6px auto;
      padding: 5px 12px;
      gap: 8px;
      max-width: 100%;
    }
    .target-label { font-size: 0.66rem; }
    .target-value { font-size: 1.28rem; }
    .hand-pill { font-size: 0.7rem; padding: 2px 7px; }

    .status-pill {
      position: relative;
      top: 0;
      left: 0;
      transform: none;
      margin: 0 auto 6px auto;
      font-size: 0.68rem;
      padding: 3px 10px;
      max-width: 100%;
    }
    .floating-toast {
      top: 76px;
      font-size: 0.78rem;
      padding: 6px 12px;
    }

    .play-cluster {
      margin-top: auto;
      margin-bottom: auto;
      padding: 11px 10px;
      gap: 9px;
      width: 100%;
      max-width: 420px;
      border-radius: 20px;
    }
    .academy-coach-card { padding: 8px 10px; gap: 4px; }
    .academy-lesson-title { font-size: 0.78rem; }
    .academy-coach-text { font-size: 0.72rem; line-height: 1.3; }
    .academy-step-hint { font-size: 0.69rem; padding: 4px 8px; }
    .expr-preview { padding: 4px 10px; font-size: 0.76rem; min-height: 26px; }
    .tiles-row { gap: 10px 18px; min-height: 76px; }
    .tiles-row.grid-6 { gap: 8px 12px; }
    .ops-strip { gap: 6px; padding: 5px 8px; width: 100%; justify-content: space-between; }
    .op-btn { flex: 1; width: auto; height: 40px; font-size: 1.2rem; }
    .btn-undo-inline { padding: 0 10px; height: 40px; font-size: 0.74rem; flex-shrink: 0; }

    .notebook-panel {
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: 295px;
      max-width: 84vw;
      transform: translateX(100%);
      z-index: 245;
      background: rgba(8, 13, 25, 0.98);
      backdrop-filter: blur(10px);
      box-shadow: -12px 0 36px rgba(0, 0, 0, 0.75);
    }
    .notebook-panel.open { transform: translateX(0); }
    .notebook-header {
      padding: 14px 16px;
      padding-top: max(14px, env(safe-area-inset-top));
      font-size: 0.84rem;
      background: rgba(13, 19, 34, 0.98);
    }
    .notebook-list {
      padding: 12px 12px 24px 12px;
    }
  }
</style>
</head>
<body>
  <div class="bg-grid"></div>

  <!-- PORTADA INICIAL DE MODOS (#splash-screen) -->
  <div id="splash-screen" role="dialog" aria-modal="true" aria-labelledby="splash-title-el">
    <div class="app-logo-badge">24</div>
    <h1 class="app-title" id="splash-title-el">Make 24</h1>
    <p class="app-subtitle">Combina todas las fichas numéricas con las operaciones (+, −, ×, ÷) para conseguir 24 o otro objetivo</p>


    <section class="splash-profile-panel" aria-label="Mi perfil de jugador">
      <div class="splash-profile-avatar" id="splash-profile-avatar" data-stage="1">🦊</div>
      <div class="splash-profile-main">
        <div class="splash-profile-greeting" id="splash-profile-name">¡Qué bien tenerte aquí!</div>
      </div>
      <button type="button" class="splash-profile-edit" id="btn-splash-edit-profile">👤 Mi perfil</button>
    </section>

    <div class="mode-cards-layout" id="splash-mode-cards">
      <!-- Fila superior (3 tarjetas — Progresión principal) -->
      <div class="mode-row mode-row-top">
        <div class="mode-card mode-academy" data-splash-mode="academy" role="button" tabindex="0">
          <span class="new-pill">EMPIEZA AQUÍ</span>
          <div class="icon">🎓</div>
          <div>
            <h3>Academia Guiada 24</h3>
            <p>8 lecciones paso a paso desde pares directos hasta fracciones</p>
            <div class="mode-progress-badge" id="splash-academy-progress">Lección 1/8</div>
          </div>
        </div>

        <div class="mode-card mode-main" data-splash-mode="classic" role="button" tabindex="0">
          <span class="new-pill">MODO PRINCIPAL</span>
          <div class="icon">🚀</div>
          <div>
            <h3>Campaña Clásica 24</h3>
            <p>Objetivo 24 con progresión de niveles y reto sorpresa de 20s</p>
          </div>
        </div>

        <div class="mode-card mode-formula" data-splash-mode="formula" role="button" tabindex="0">
          <span class="new-pill">TECLADO</span>
          <div class="icon">⌨️</div>
          <div>
            <h3>Expresión Directa 24</h3>
            <p>Escribe la fórmula completa a mano<br>(ej. (4×2)×(2+1))</p>
          </div>
        </div>
      </div>

      <!-- Fila inferior (3 tarjetas — Objetivo Variable, Mano Propia y MAKE ??? último) -->
      <div class="mode-row mode-row-bottom">
        <div class="mode-card mode-variable" data-splash-mode="variable" role="button" tabindex="0">
          <span class="new-pill">MODO DUAL</span>
          <div class="icon">🎲</div>
          <div>
            <h3>Objetivo Variable</h3>
            <p>(12, 16, 18, 20, 24, 30 o 36)<br>Cada ronda cambia la meta numérica</p>
          </div>
        </div>

        <div class="mode-card" data-splash-mode="custom" role="button" tabindex="0">
          <span class="new-pill">SIN PUNTOS</span>
          <div class="icon">🛠️</div>
          <div>
            <h3>Crear Mano Propia</h3>
            <p>Elige 4 números y una meta verificada al instante</p>
            <div class="mode-progress-badge" id="splash-review-count" style="display:none;"></div>
          </div>
        </div>

        <div class="mode-card mode-cifras" data-splash-mode="cifras" role="button" tabindex="0">
          <span class="new-pill">6 FICHAS</span>
          <div class="icon">🔢</div>
          <div>
            <h3>MAKE ???</h3>
            <p>Meta 1-999 con 6 fichas (1-99)<br>¡Usa todas y acércate al máximo!</p>
            <div class="mode-progress-badge cifras-badge" id="splash-cifras-progress">Ronda 1 · Nivel 1</div>
          </div>
        </div>
      </div>
    </div>

    
  </div>

  <!-- Modal Anuncio de Subida de Nivel -->
  <div class="levelup-overlay" id="levelup-overlay">
    <div class="levelup-card">
      <div class="levelup-ribbon">🏆 ¡ASCENSO DE NIVEL!</div>
      <div class="levelup-number" id="levelup-num">NIVEL 2</div>
      <div class="levelup-rank-pill" id="levelup-rank">⚡ Calculista</div>
      <div class="levelup-skill-box">
        <div class="levelup-skill-title">✨ Nueva fase desbloqueada</div>
        <div class="levelup-skill-desc" id="levelup-skill">Sumas o restas previas para formar factores</div>
      </div>
      <button class="btn-continue" id="btn-close-levelup">¡A por el siguiente reto! 🚀</button>
    </div>
  </div>

  <!-- Modal Final de Academia Completada -->
  <div class="levelup-overlay" id="mode-completed-overlay">
    <div class="levelup-card">
      <div class="levelup-ribbon">🎓 ACADEMIA COMPLETADA</div>
      <div class="levelup-number">¡Modo completado!</div>
      <div class="levelup-rank-pill" id="mode-completed-badge">8/8 lecciones superadas</div>
      <div class="levelup-skill-box">
        <div class="levelup-skill-title">🏅 Resumen del recorrido</div>
        <div class="levelup-skill-desc">Has dominado todas las estrategias de Make 24, desde multiplicaciones directas hasta fracciones intermedias.</div>
      </div>
      <div class="mode-completed-actions">
        <button class="btn-continue" id="btn-restart-academy">🔄 Reiniciar Academia desde la lección 1</button>
        <button class="btn-secondary-modal" id="btn-back-lobby-completed">🏠 Volver al menú principal</button>
      </div>
    </div>
  </div>

  <!-- Modal Constructor de Mano Propia -->
  <div class="custom-modal" id="custom-modal">
    <div class="custom-card">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <h3 style="margin:0; font-size:1.15rem;">🛠️ Crea tu Mano Numérica</h3>
        <button id="btn-close-custom">✕</button>
      </div>
      <div style="font-size:0.78rem; color:#94a3b8;">
        Introduce 4 números del 1 al 9 y el objetivo que quieres alcanzar:
      </div>
      <div class="custom-grid-4">
        <input type="number" id="cust-n1" class="custom-num-input" min="1" max="9" value="3" />
        <input type="number" id="cust-n2" class="custom-num-input" min="1" max="9" value="3" />
        <input type="number" id="cust-n3" class="custom-num-input" min="1" max="9" value="8" />
        <input type="number" id="cust-n4" class="custom-num-input" min="1" max="9" value="8" />
      </div>
      <div style="display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:8px;">
        <span style="font-size:0.8rem; font-weight:800; color:#cbd5e1;">🎯 Objetivo:</span>
        <input type="number" id="cust-target" class="custom-num-input" style="width:96px; font-size:1.1rem; padding:6px;" min="1" max="100" value="24" />
      </div>
      <button type="button" class="btn-secondary-modal" id="btn-random-custom" style="width:100%;margin:4px 0 10px;">🎲 Operación aleatoria</button>
      <div class="custom-preview-box">
        <div class="custom-preview-eq" id="custom-preview-eq">[3, 3, 8, 8] → 24</div>
        <div class="custom-preview-status" id="custom-preview-status" style="color:#34d399;">✅ Tiene solución exacta</div>
      </div>
      <button class="btn-continue" id="btn-apply-custom">🚀 Cargar en la Mesa</button>
      <h4 style="margin:16px 0 0;">📌 Para repasar</h4>
      <div class="review-list" id="review-list"></div>
    </div>
  </div>

  <!-- PERFIL DE JUGADOR -->
  <div class="profile-modal" id="profile-modal" role="dialog" aria-modal="true" aria-labelledby="profile-modal-title">
    <div class="profile-card">
      <div style="font-size:2.4rem; margin-bottom:5px;" id="profile-preview-avatar">🦊</div>
      <h2 id="profile-modal-title">¡Crea tu perfil!</h2>
      <p id="profile-modal-copy">Elige un nombre y una mascota para acompañarte en tus retos.</p>
      <div class="profile-game-intro">
        <div class="profile-game-intro-title">🎯 ¡Tu aventura en Make 24!</div>
        <p>Combina los cuatro números usando operaciones matemáticas para alcanzar el objetivo. Supera retos, descubre nuevas formas de resolverlos y haz evolucionar a tu mascota mientras aprendes.</p>
      </div>
      <label for="profile-name-input" style="display:block;text-align:left;font-weight:800;font-size:.85rem;">Tu nombre o apodo</label>
      <input id="profile-name-input" class="profile-name-input" maxlength="18" autocomplete="nickname" placeholder="Máximo 18 caracteres" />
      <div style="text-align:left;font-weight:800;font-size:.85rem;">Elige tu mascota</div>
      <div class="avatar-options" id="avatar-options">
        <button type="button" class="avatar-choice selected" data-avatar="🦊"><span class="avatar-animal-emoji">🦊</span><span class="avatar-animal-name">Zorro</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐼"><span class="avatar-animal-emoji">🐼</span><span class="avatar-animal-name">Panda</span></button>
        <button type="button" class="avatar-choice" data-avatar="🦉"><span class="avatar-animal-emoji">🦉</span><span class="avatar-animal-name">Búho</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐱"><span class="avatar-animal-emoji">🐱</span><span class="avatar-animal-name">Gato</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐸"><span class="avatar-animal-emoji">🐸</span><span class="avatar-animal-name">Rana</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐯"><span class="avatar-animal-emoji">🐯</span><span class="avatar-animal-name">Tigre</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐰"><span class="avatar-animal-emoji">🐰</span><span class="avatar-animal-name">Conejo</span></button>
        <button type="button" class="avatar-choice" data-avatar="🐵"><span class="avatar-animal-emoji">🐵</span><span class="avatar-animal-name">Mono</span></button>
      </div>
      <div class="profile-evolution" id="profile-evolution">🌱 Tu mascota crecerá contigo al subir de nivel.</div>
      <div class="profile-actions"><button type="button" class="profile-cancel" id="profile-cancel" style="display:none;">Cancelar</button><button type="button" class="profile-save" id="profile-save">¡Empezar!</button></div>
    </div>
  </div>

  <!-- FICHA COMPLETA DE PERFIL, COMO EN EQUILIBRAX -->
  <div class="pet-profile-modal" id="pet-profile-modal" role="dialog" aria-modal="true" aria-labelledby="pet-profile-title">
    <div class="pet-profile-card">
      <div class="pet-profile-head"><h2 id="pet-profile-title">👤 Mi perfil</h2><button class="pet-profile-close" id="btn-close-pet-profile" type="button">Cerrar ✕</button></div>
      <p class="pet-profile-intro">Tu mascota evoluciona contigo: consigue las 5 auras y desbloquea la corona de maestro en el nivel 5.</p>
      <div class="pet-profile-grid">
        <section class="pet-profile-left">
          <div class="pet-preview"><div class="pet-avatar-aura-wrap" id="pet-profile-aura-wrap"><span class="pet-preview-avatar" id="pet-profile-avatar">🦊</span><span class="pet-master-crown" id="pet-profile-crown" aria-label="Corona de maestro" title="Corona de maestro">👑</span></div><strong class="pet-preview-name" id="pet-profile-name">Jugador</strong></div>
          <button type="button" class="pet-profile-edit-btn" id="btn-edit-from-pet-profile">✏️ Editar nombre y mascota</button>
          <div class="pet-evolution-box" id="pet-evolution-detail">🌱 Tu mascota irá ganando aura al subir de nivel.</div>
          <div class="pet-master-info" id="pet-master-info" role="status" aria-live="polite">👑 <strong>Corona de maestro</strong><br>Se desbloquea al alcanzar el <strong>nivel 5</strong>, junto con la quinta y última aura.</div>
        </section>
        <section class="pet-profile-right" aria-labelledby="pet-learning-title">
          <h3 id="pet-learning-title">📚 Mi recorrido de aprendizaje</h3><p class="pet-learning-intro">Tu progreso, nivel y modos completados.</p>
          <div class="pet-level-progress"><div class="pet-level-progress-top"><span id="pet-level-label">⭐ Nivel 1</span><span id="pet-level-xp">0 / 250 XP</span></div><div class="pet-course-bar"><span id="pet-level-xp-fill" style="width:0%"></span></div></div>
          <div id="pet-curriculum-progress"></div>
        </section>
      </div>
      <div class="pet-profile-footer"><span class="pet-reset-hint">Tu nombre y mascota se conservarán si reinicias el progreso.</span><button type="button" class="pet-profile-reset-btn" id="btn-open-profile-reset">↻ Reiniciar todos los puntos</button></div>
    </div>
  </div>
  <div class="pet-reset-confirm" id="pet-reset-confirm" role="dialog" aria-modal="true" aria-labelledby="pet-reset-title">
    <div class="pet-reset-dialog"><h3 id="pet-reset-title">⚠️ ¿Reiniciar tu progreso?</h3><p>Volverás al nivel 1 y perderás XP, racha, retos resueltos y avance de Academia y MAKE ???. Tu nombre y mascota se conservarán.</p><div class="pet-reset-dialog-actions"><button type="button" class="pet-reset-cancel" id="btn-cancel-profile-reset">Cancelar</button><button type="button" class="pet-reset-confirm-btn" id="btn-confirm-profile-reset">Sí, reiniciar</button></div></div>
  </div>

  <!-- HUD SUPERIOR -->
  <div class="hud-top">
    <div class="player-profile">
      <button id="btn-home" title="Menú principal">🏠</button>
      <button id="btn-player-profile" class="profile-avatar-btn" title="Abrir mi perfil" aria-label="Abrir mi perfil"><span class="profile-avatar-emoji">🦊</span></button>
      <span class="profile-player-name" id="hud-player-name">Jugador</span>
      <div class="level-badge" id="level-badge" tabindex="0">
        <span style="font-size: 0.56rem; color: #c7d2fe;">NIVEL <span id="player-lvl" style="font-size: 0.96rem; color: #ffffff;">1</span></span>
        <span class="level-rank-tag" id="rank-name">🌱 Aprendiz</span>
        <div class="level-tooltip-popup" id="structure-chip-hud">Fase 1 · Muy Fácil (Parejas directas)</div>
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
      <div class="timer-pill" id="timer-pill" title="Tiempo restante">⏱️<span id="timer-val">60s</span></div>
      <div class="surprise-banner-hud" id="surprise-banner-hud" title="¡Reto sorpresa de 20 segundos! Resuélvelo antes de que llegue a 0 para ganar 100 pts">⚡ SORPRESA · 100 PTS</div>
      <div class="learn-pill" id="learn-pill" title="Modo de aprendizaje guiado sin presión de reloj">🎓 Sin reloj</div>
      <div class="streak-pill" title="Racha de victorias">🔥<span id="streak-val">0</span></div>
      <span id="mode-badge-hud" class="mode-badge-hud">🚀 CLÁSICO</span>
    </div>

    <div class="toolbar">
      <button id="btn-hint" class="btn-hint" title="Pedir pista (H)">💡 <span class="btn-text-hide">Pista</span></button>
      <button id="btn-cifras-submit" class="btn-cifras-submit" style="display:none;" title="Validar resultado final con las 6 fichas">✅ <span class="btn-text-hide">Plantarse</span></button>
      <button id="btn-surrender" class="btn-surrender" title="Rendirse y ver solución paso a paso (S)">🏳️ <span class="btn-text-hide">Solución</span></button>
      <button id="btn-notebook-toggle" title="Cuaderno de pasos">📒</button>
      <button id="btn-next" class="btn-primary" title="Nueva mano (N)">🎲 <span class="btn-text-hide">Nueva</span></button>
      <button id="btn-sound" title="Audio">🔊</button>
    </div>
  </div>

  <!-- ARENA CENTRAL + CUADERNO -->
  <div class="main-arena">
    <div class="stage" id="stage">
      <canvas id="fx-canvas"></canvas>
      <div class="final-countdown-overlay" id="final-countdown-overlay" aria-hidden="true">
        <div class="final-countdown-num" id="final-countdown-num">10</div>
        <div class="final-countdown-sub">¡Últimos segundos!</div>
      </div>

      <div class="target-board-center">
        <span class="target-label">🎯 Objetivo</span>
        <span class="target-value" id="target-value-el">24</span>
        <span class="hand-pill" id="target-hand-pill">6 · 4 · 1 · 1</span>
        <span class="hand-pill" id="academy-progress-pill" style="display:none; color:#6ee7b7; border-color:rgba(52,211,153,0.45); background:rgba(16,185,129,0.14);">Lección 1/8</span>
      </div>

      <div class="status-pill" id="status-pill">1º Elige una ficha · Teclado: su número y + − * /</div>
      <div class="floating-toast" id="floating-toast">Mensaje</div>

      <div class="play-cluster" id="play-cluster">
        <!-- Barra de estado para MAKE ??? -->
        <div class="cifras-status-bar" id="cifras-status-bar">
          <span id="cifras-round-badge" style="color:#fda4af;">🔢 MAKE ??? · NIVEL 1 · RONDA 1/5</span>
          <span id="cifras-best-badge" style="color:#fde047;">Mejor aprox.: —</span>
        </div>

        <div class="academy-coach-card" id="academy-coach-card">
          <div class="academy-top-bar">
            <span class="academy-lesson-badge" id="academy-lesson-badge">LECCIÓN 1 / 8</span>
            <span class="academy-lesson-title" id="academy-lesson-title">Multiplicación directa</span>
          </div>
          <div class="academy-coach-text" id="academy-coach-text">
            Busca dos fichas que multiplicadas den 24 (como 6 × 4) y absorbe los 1s multiplicando.
          </div>
          <div class="academy-step-hint" id="academy-step-hint">
            👉 Paso sugerido: toca 6, luego × y luego 4
          </div>
        </div>

        <div class="variable-input-switch" id="variable-input-switch" role="group" aria-label="Forma de introducir operaciones">
          <button type="button" class="variable-input-tab active" id="btn-variable-tiles" data-variable-input="tiles" aria-pressed="true">🧩 Clicar fichas</button>
          <button type="button" class="variable-input-tab" id="btn-variable-direct" data-variable-input="direct" aria-pressed="false">⌨️ Expresión directa</button>
        </div>

        <div class="expr-preview" id="expr-preview">
          <span class="expr-slot" id="slot-a">1º Ficha</span>
          <span id="slot-op" style="color:#64748b;">·</span>
          <span class="expr-slot" id="slot-b">Operación</span>
        </div>

        <div class="hint-banner" id="hint-banner"></div>

        <div class="tiles-row" id="tiles-row"></div>

        <!-- MODO EXPRESIÓN DIRECTA -->
        <div class="formula-box" id="formula-box">
          <div class="formula-input-row">
            <input
              type="text"
              id="formula-input"
              class="formula-input"
              autocomplete="off"
              autocorrect="off"
              autocapitalize="off"
              spellcheck="false"
              placeholder="Ej: (6 + 6) * 2 o 6+6+6+6"
            />
            <button type="button" id="btn-check-formula" class="btn-check-formula">Comprobar ✓</button>
          </div>
          <div class="formula-live-bar">
            <span id="formula-tiles-status" style="color:#cbd5e1;">Fichas usadas: 0 / 4</span>
            <span id="formula-eval-val" class="formula-eval-val">Resultado: —</span>
          </div>
          <div class="formula-keypad" id="formula-keypad">
            <button type="button" class="fkey-btn op-plus" data-fkey="+">+</button>
            <button type="button" class="fkey-btn op-minus" data-fkey="-">−</button>
            <button type="button" class="fkey-btn op-times" data-fkey="*">×</button>
            <button type="button" class="fkey-btn op-divide" data-fkey="/">÷</button>
            <button type="button" class="fkey-btn" data-fkey="(">(</button>
            <button type="button" class="fkey-btn" data-fkey=")">)</button>
            <button type="button" class="fkey-btn" id="btn-fkey-back" title="Borrar último carácter">⌫</button>
            <button type="button" class="fkey-btn" id="btn-fkey-clear" title="Limpiar expresión">Limpiar</button>
          </div>
        </div>

        <!-- BOTONERA CLÁSICA PASO A PASO -->
        <div class="ops-strip" id="ops-strip">
          <button class="op-btn op-plus" data-op="+" disabled>+</button>
          <button class="op-btn op-minus" data-op="-" disabled>−</button>
          <button class="op-btn op-times" data-op="*" disabled>×</button>
          <button class="op-btn op-divide" data-op="/" disabled>÷</button>
          <button class="btn-undo-inline" id="btn-undo" disabled title="Deshacer paso (Ctrl+Z)">↩️ Deshacer</button>
        </div>
      </div>

      <!-- MODAL VICTORIA / BANDERA BLANCA / MAKE ??? -->
      <div class="victory-overlay" id="victory-overlay">
        <div class="victory-modal" id="victory-modal">
          <div class="stars-row" id="victory-icon">⭐⭐⭐</div>
          <div class="victory-title" id="victory-title">¡Objetivo Alcanzado!</div>
          <div class="victory-sol" id="victory-sol">(6 × 4) × 1 × 1 = 24</div>
          <div class="victory-strategy" id="victory-strategy"></div>
          <div class="victory-expr" id="victory-expr">Mano inicial: 6 · 4 · 1 · 1</div>
          <div class="victory-stats">
            <div><span id="vic-stat1-lbl">Tiempo:</span><br><strong id="vic-steps">12s</strong></div>
            <div><span id="vic-stat2-lbl">Recompensa:</span><br><strong id="vic-xp">+60 XP</strong></div>
            <div><span id="vic-stat3-lbl">Racha:</span><br><strong id="vic-streak">1</strong></div>
          </div>
          <div style="display:flex; flex-direction:column; gap:8px;">
            <button class="btn-continue" id="btn-continue">Siguiente Reto ➔</button>
            <button class="btn-secondary-modal" id="btn-retry-hand" style="display:none;">🔄 Reintentar esta misma mano</button>
          </div>
        </div>
      </div>
    </div>

    <div class="notebook-backdrop" id="notebook-backdrop"></div>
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
  // La progresión inicial es deliberadamente más pausada para que el alumnado
  // tenga tiempo de practicar antes de subir de nivel.
  function pointsForNextLevel(level) {
    const n = Math.max(1, Number(level) || 1);
    return Math.min(700, 250 + (n - 1) * 50);
  }
  function totalProgressXP() {
    let total = Math.max(0, Number(profile.xp) || 0);
    for (let lvl = 1; lvl < Math.max(1, Number(profile.level) || 1); lvl++) total += pointsForNextLevel(lvl);
    return total;
  }
  const HINT_COST = 10;
  const CIFRAS_SECONDS = 75;
  const CLASSIC_SECONDS = 60;
  const SURPRISE_SECONDS = 20;
  const CIFRAS_ROUNDS_PER_LEVEL = 5;
  const CIFRAS_EXACT_BONUS = 50;
  const STORAGE_KEY = "make24_lab_save_v3";
  const RANKS = ["🌱 Aprendiz", "⚡ Calculista", "🎯 Estratega", "🔥 Maestro 24", "👑 Gran Maestro"];

  const ACADEMY_LESSONS = [
    {
      title: "1. Pareja directa con 1s",
      tip: "Los 1s no cambian un producto: multiplica 6 × 4 para obtener 24 y luego multiplica por los 1s.",
      target: 24,
      hand: [6, 4, 1, 1],
      steps: ["6 × 4 = 24", "24 × 1 = 24", "24 × 1 = 24"]
    },
    {
      title: "2. Sumar para construir un factor",
      tip: "Necesitas dos factores que multiplicados den 24 (como 8 × 3). Suma 2 + 1 para formar 3.",
      target: 24,
      hand: [8, 2, 1, 1],
      steps: ["2 + 1 = 3", "8 × 3 = 24", "24 × 1 = 24"]
    },
    {
      title: "3. Restar para ajustar",
      tip: "5 × 5 da 25, muy cerca de 24. Construye un 1 con 2 − 1 y réstalo.",
      target: 24,
      hand: [5, 5, 2, 1],
      steps: ["2 − 1 = 1", "5 × 5 = 25", "25 − 1 = 24"],
      formula: "5 × 5 − (2 − 1)"
    },
    {
      title: "4. Dos bloques independientes",
      tip: "Forma dos sumas o productos por separado (por ejemplo 4 + 2 = 6 y 3 + 1 = 4) y luego multiplícalos.",
      target: 24,
      hand: [4, 2, 3, 1],
      steps: ["4 + 2 = 6", "3 + 1 = 4", "6 × 4 = 24"]
    },
    {
      title: "5. División limpia",
      tip: "Usa la división para reducir un número grande antes de multiplicar: 6 ÷ 2 = 3, y luego 8 × 3 = 24.",
      target: 24,
      hand: [8, 6, 2, 1],
      steps: ["6 ÷ 2 = 3", "8 × 3 = 24", "24 × 1 = 24"]
    },
    {
      title: "6. Globos negativos (−)",
      tip: "Las fichas rojas son globos negativos. Restar un globo negativo suma: 20 − (−4) = 24.",
      target: 24,
      hand: [5, 4, 2, 6],
      steps: ["2 − 6 = -4", "5 × 4 = 20", "20 − (-4) = 24"],
      formula: "5 × 4 − (2 − 6)"
    },
    {
      title: "7. Fracción intermedia",
      tip: "A veces una fracción es la llave: 1 ÷ 3 = 1/3, y luego 72 × (1/3) = 24.",
      target: 24,
      hand: [8, 9, 3, 1],
      steps: ["8 × 9 = 72", "1 ÷ 3 = 1/3", "72 × 1/3 = 24"]
    },
    {
      title: "8. Clásico experto (1, 3, 4, 6)",
      tip: "Un clásico de Make 24: forma 6 ÷ (1 − 3/4) = 24 paso a paso.",
      target: 24,
      hand: [1, 3, 4, 6],
      steps: ["3 ÷ 4 = 3/4", "1 − 3/4 = 1/4", "6 ÷ 1/4 = 24"]
    }
  ];

  const PROGRESSIVE_TIERS = [
    {
      level: 1,
      label: "Fase 1 · Muy Fácil",
      desc: "Parejas directas (6×4, 8×3) sin divisiones",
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
      curated: [
        [1, 3, 4, 6], [3, 3, 8, 8], [1, 5, 5, 5],
        [1, 4, 5, 6], [4, 4, 7, 7], [1, 6, 6, 8]
      ],
      requireIntSteps: false, maxIntermediate: 200, avoidNegative: false, allowDivision: true
    }
  ];

  let profile = {
    xp: 0,
    level: 1,
    streak: 0,
    mode: "classic",
    solvedCount: 0,
    academyIdx: 0,
    cifrasRound: 1,
    cifrasLevel: 1,
    cifrasBestScore: 0,
    playerName: "",
    avatar: "🦊",
    profileCreated: false,
    review: []
  };
  let usedSignatures = new Set();
  let isCustomHandMode = false;
  let variableInputMode = 'tiles'; // 'tiles' o 'direct' dentro de Objetivo Variable
  const isDirectEntryMode = () => profile.mode === 'formula' || (profile.mode === 'variable' && variableInputMode === 'direct');
  let customHandData = { hand: [3, 3, 8, 8], target: 24 };

  // Reto sorpresa relámpago en campaña clásica (20s)
  let isSurpriseChallenge = false;
  let levelGamesPlayed = {};
  let surpriseTargetGameByLevel = {};
  let surpriseTriggeredInLevel = {};

  function getSurpriseTargetForLevel(lvl) {
    if (!surpriseTargetGameByLevel[lvl]) {
      surpriseTargetGameByLevel[lvl] = Math.floor(Math.random() * 4) + 3;
    }
    return surpriseTargetGameByLevel[lvl];
  }

  const MEMORY_FALLBACK = { current: null };

  function getParentWin() {
    try {
      if (window.parent && window.parent !== window && window.parent.location && window.parent.location.origin === window.location.origin) {
        return window.parent;
      }
    } catch (_) {}
    return null;
  }

  function readFromParentUrl() {
    const pw = getParentWin();
    if (!pw) return null;
    try {
      const params = new URLSearchParams(pw.location.search);
      const b64 = params.get("m24p");
      if (!b64) return null;
      const bin = atob(b64.replace(/-/g, "+").replace(/_/g, "/"));
      const bytes = Uint8Array.from(bin, c => c.charCodeAt(0));
      return new TextDecoder().decode(bytes);
    } catch (_) {
      return null;
    }
  }

  function writeToParentUrl(serialized) {
    const pw = getParentWin();
    if (!pw) return;
    try {
      const bytes = new TextEncoder().encode(serialized);
      let bin = "";
      bytes.forEach(b => { bin += String.fromCharCode(b); });
      const b64 = btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
      const url = new URL(pw.location.href);
      url.searchParams.set("m24p", b64);
      pw.history.replaceState(null, "", url.toString());
    } catch (_) {}
  }

  function readPersistedRaw() {
    const pw = getParentWin();
    if (pw) {
      try {
        const pls = pw.localStorage.getItem(STORAGE_KEY);
        if (pls) return pls;
      } catch (_) {}
    }
    try {
      const ls = window.localStorage.getItem(STORAGE_KEY);
      if (ls) return ls;
    } catch (_) {}
    const fromUrl = readFromParentUrl();
    if (fromUrl) return fromUrl;
    try {
      const ss = window.sessionStorage.getItem(STORAGE_KEY);
      if (ss) return ss;
    } catch (_) {}
    try {
      if (window.name && window.name.startsWith("MAKE24_SAVE:")) {
        return window.name.slice("MAKE24_SAVE:".length);
      }
    } catch (_) {}
    return MEMORY_FALLBACK.current;
  }

  function writePersistedRaw(serialized) {
    MEMORY_FALLBACK.current = serialized;
    const pw = getParentWin();
    if (pw) {
      try { pw.localStorage.setItem(STORAGE_KEY, serialized); } catch (_) {}
    }
    try { window.localStorage.setItem(STORAGE_KEY, serialized); } catch (_) {}
    try { window.sessionStorage.setItem(STORAGE_KEY, serialized); } catch (_) {}
    try { window.name = "MAKE24_SAVE:" + serialized; } catch (_) {}
    writeToParentUrl(serialized);
  }

  function loadProgress() {
    try {
      const raw = readPersistedRaw();
      if (!raw) return;
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object") {
        profile.xp = Number(parsed.xp) || 0;
        profile.level = Math.max(1, Number(parsed.level) || 1);
        profile.streak = Number(parsed.streak) || 0;
        profile.solvedCount = Number(parsed.solvedCount) || 0;
        profile.academyIdx = Math.max(0, Math.min(ACADEMY_LESSONS.length, Number(parsed.academyIdx) || 0));
        profile.cifrasRound = Math.max(1, Number(parsed.cifrasRound) || 1);
        profile.cifrasLevel = Math.max(1, Number(parsed.cifrasLevel) || 1);
        profile.cifrasBestScore = Math.max(0, Number(parsed.cifrasBestScore) || 0);
        profile.playerName = typeof parsed.playerName === 'string' ? parsed.playerName.slice(0, 18) : '';
        const validAvatars = ['🦊','🐼','🦉','🐱','🐸','🐯','🐰','🐵','🐶','🐻','🐧','🐢','🦁'];
        profile.avatar = validAvatars.includes(parsed.avatar) ? parsed.avatar : '🦊';
        profile.profileCreated = Boolean(parsed.profileCreated) && !!profile.playerName.trim();
        if (["classic", "academy", "formula", "cifras", "variable"].includes(parsed.mode)) {
          profile.mode = parsed.mode;
        }
        if (Array.isArray(parsed.review)) {
          profile.review = parsed.review.filter(x => x && Array.isArray(x.hand) && x.hand.length === 4 &&
            x.hand.every(n => Number.isInteger(n) && n >= 1 && n <= 9) && Number.isFinite(x.target)).slice(0, 20);
        }
        if (Array.isArray(parsed.usedSignatures)) {
          usedSignatures = new Set(parsed.usedSignatures.slice(-120));
        }
      }
    } catch (_) {}
  }

  function saveProgress() {
    try {
      const serialized = JSON.stringify({
        xp: profile.xp,
        level: profile.level,
        streak: profile.streak,
        mode: profile.mode,
        solvedCount: profile.solvedCount,
        academyIdx: profile.academyIdx,
        cifrasRound: profile.cifrasRound,
        cifrasLevel: profile.cifrasLevel,
        cifrasBestScore: profile.cifrasBestScore,
        playerName: profile.playerName,
        avatar: profile.avatar,
        profileCreated: profile.profileCreated,
        review: profile.review,
        usedSignatures: Array.from(usedSignatures).slice(-120)
      });
      writePersistedRaw(serialized);
    } catch (_) {}
  }

  loadProgress();

  /* =========================================================
     SISTEMA DE SONIDO SINTETIZADO WEB AUDIO
     ========================================================= */
  let soundEnabled = true;
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  let audioCtx = null;
  let rushMusicInterval = null;
  let rushStepIdx = 0;

  function playTone(freq, type, duration, vol, delay, endFreq) {
    if (!soundEnabled || !AudioCtx) return;
    try {
      if (!audioCtx) audioCtx = new AudioCtx();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const now = audioCtx.currentTime + (delay || 0);
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type || 'sine';
      osc.frequency.setValueAtTime(freq, now);
      if (typeof endFreq === 'number') {
        osc.frequency.exponentialRampToValueAtTime(Math.max(40, endFreq), now + (duration || 0.14));
      }
      gain.gain.setValueAtTime(vol || 0.1, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + (duration || 0.12));
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + (duration || 0.12));
    } catch (_) {}
  }

  // Fanfarria especial + traca de fuegos artificiales al acertar el número exacto en MAKE ???
  function playExactJackpotFanfare() {
    const melody = [
      { f: 523.25, t: 'triangle', d: 0.16, v: 0.18, del: 0.00 },
      { f: 659.25, t: 'triangle', d: 0.16, v: 0.18, del: 0.11 },
      { f: 783.99, t: 'triangle', d: 0.16, v: 0.19, del: 0.22 },
      { f: 1046.50, t: 'triangle', d: 0.28, v: 0.22, del: 0.34 },
      { f: 1318.51, t: 'sine',     d: 0.24, v: 0.16, del: 0.52 },
      { f: 1567.98, t: 'triangle', d: 0.45, v: 0.22, del: 0.66 },
      { f: 1046.50, t: 'sine',     d: 0.18, v: 0.14, del: 0.88 },
      { f: 1567.98, t: 'triangle', d: 0.55, v: 0.22, del: 1.02 }
    ];
    melody.forEach(n => playTone(n.f, n.t, n.d, n.v, n.del));

    // Silbidos y estallidos simulados de fuegos artificiales
    const bursts = [0.25, 0.58, 0.92, 1.24];
    bursts.forEach((bDel, idx) => {
      playTone(340 + idx * 90, 'sine', 0.18, 0.08, bDel, 1150 + idx * 140);
      playTone(920 - idx * 80, 'sawtooth', 0.22, 0.07, bDel + 0.16, 140);
    });
  }

  const RUSH_NOTES = [587.33, 698.46, 880.00, 698.46, 659.25, 783.99, 987.77, 1174.66];
  function startSurpriseRushMusic() {
    stopSurpriseRushMusic();
    rushStepIdx = 0;
    const tick = () => {
      if (!isSurpriseChallenge || roundCompleted || surrendered) {
        stopSurpriseRushMusic();
        return;
      }
      const note = RUSH_NOTES[rushStepIdx % RUSH_NOTES.length];
      playTone(note, 'triangle', 0.13, 0.08, 0);
      if (rushStepIdx % 2 === 0) {
        playTone(146.83, 'sawtooth', 0.11, 0.045, 0);
      }
      rushStepIdx++;
    };
    tick();
    rushMusicInterval = setInterval(tick, 220);
  }

  function stopSurpriseRushMusic() {
    if (rushMusicInterval) {
      clearInterval(rushMusicInterval);
      rushMusicInterval = null;
    }
  }

  const sfx = {
    pop: () => playTone(430, 'sine', 0.08, 0.1, 0),
    select: () => playTone(560, 'triangle', 0.09, 0.1, 0),
    tick: () => playTone(880, 'sine', 0.06, 0.09, 0),
    hint: () => { playTone(660, 'sine', 0.1, 0.11, 0); playTone(880, 'sine', 0.14, 0.11, 0.07); },
    merge: () => { playTone(520, 'triangle', 0.11, 0.11, 0); playTone(780, 'triangle', 0.15, 0.11, 0.05); },
    error: () => { playTone(620, 'sine', 0.13, 0.13, 0); playTone(290, 'sawtooth', 0.18, 0.08, 0.04); },
    surrender: () => { playTone(392, 'sine', 0.16, 0.1, 0); playTone(311, 'sine', 0.24, 0.1, 0.12); },
    levelUp: () => [523.25, 659.25, 783.99, 1046.50, 1318.51].forEach((f, i) => playTone(f, 'triangle', 0.34, 0.16, i * 0.09)),
    win: () => [523.25, 659.25, 783.99, 1046.50].forEach((f, i) => playTone(f, 'triangle', 0.28, 0.14, i * 0.08)),
    jackpot: playExactJackpotFanfare
  };

  /* =========================================================
     PARTÍCULAS Y EFECTOS VISUALES (INCLUYE FUEGOS ARTIFICIALES)
     ========================================================= */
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
        vRot: (Math.random() - 0.5) * 12,
        trail: false
      });
    }
  }

  function launchFireworkBurst(bx, by) {
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#fb7185', '#ffffff'];
    const count = 58;
    for (let i = 0; i < count; i++) {
      const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.12;
      const speed = 3.2 + Math.random() * 7.2;
      particles.push({
        x: bx,
        y: by,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed - 1.2,
        size: Math.random() * 4.5 + 2.5,
        color: pal[i % pal.length],
        alpha: 1,
        gravity: 0.12,
        rotation: Math.random() * 360,
        vRot: (Math.random() - 0.5) * 14,
        trail: true
      });
    }
  }

  function triggerExactFireworksShow() {
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const spots = [
      { x: w * 0.22, y: h * 0.30, delay: 0 },
      { x: w * 0.78, y: h * 0.28, delay: 220 },
      { x: w * 0.50, y: h * 0.22, delay: 440 },
      { x: w * 0.32, y: h * 0.48, delay: 720 },
      { x: w * 0.68, y: h * 0.46, delay: 960 }
    ];
    spots.forEach(s => {
      setTimeout(() => launchFireworkBurst(s.x, s.y), s.delay);
    });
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
      if (p.trail) {
        fxCtx.save();
        fxCtx.globalAlpha = Math.max(0, p.alpha * 0.45);
        fxCtx.strokeStyle = p.color;
        fxCtx.lineWidth = Math.max(1.5, p.size * 0.55);
        fxCtx.beginPath();
        fxCtx.moveTo(p.x, p.y);
        fxCtx.lineTo(p.x - p.vx * 2.4, p.y - p.vy * 2.4);
        fxCtx.stroke();
        fxCtx.restore();
      }
      p.x += p.vx;
      p.y += p.vy;
      p.vy += p.gravity;
      if (p.trail) {
        p.vx *= 0.975;
        p.vy *= 0.975;
      }
      p.rotation += p.vRot;
      p.alpha -= p.trail ? 0.015 : 0.017;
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

  /* =========================================================
     MOTOR HEURÍSTICO PARA MAKE ??? (6 FICHAS 1-99 -> 1-999)
     ========================================================= */
  function findClosestCifrasPlan(tileObjs, targetVal) {
    let bestDiff = Infinity;
    let bestVal = null;
    let bestPath = [];
    let statesVisited = 0;
    const MAX_STATES = 6500;

    function search(arr, path) {
      if (statesVisited++ > MAX_STATES || bestDiff < EPS) return;
      if (arr.length === 1) {
        const diff = Math.abs(arr[0].value - targetVal);
        if (diff < bestDiff - 1e-7) {
          bestDiff = diff;
          bestVal = arr[0].value;
          bestPath = path;
        }
        return;
      }

      const n = arr.length;
      const seen = new Set();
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
          if (Math.abs(b) > 1e-9) {
            cands.push({ op: '/', sym: '÷', res: a / b, comm: false });
          }

          for (const c of cands) {
            if (!Number.isFinite(c.res) || Math.abs(c.res) > 50000) continue;
            const key = c.comm
              ? `${c.op}:${Math.min(a, b).toFixed(4)}:${Math.max(a, b).toFixed(4)}`
              : `${c.op}:${a.toFixed(4)}:${b.toFixed(4)}`;
            if (seen.has(key)) continue;
            seen.add(key);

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
            search(
              [...rem, { uid: null, value: c.res, label: resLabel, expr: nextExpr, origin: 'merged' }],
              [...path, stepObj]
            );
            if (bestDiff < EPS || statesVisited > MAX_STATES) return;
          }
        }
      }
    }

    search(tileObjs, []);
    return { bestVal, bestDiff, bestPath };
  }

  function computeCifrasScore(val, targetVal) {
    const diff = Math.abs(val - targetVal);
    const isExact = diff < EPS;
    if (isExact) return { score: 100 + CIFRAS_EXACT_BONUS, diff: 0, isExact: true };
    const roundedDiff = Math.round(diff * 100) / 100;
    const score = Math.max(0, Math.round(100 - diff));
    return { score, diff: roundedDiff, isExact: false };
  }

  function generateCifrasRound(cifrasLvl) {
    const target = Math.floor(Math.random() * 999) + 1;
    const hand = [];
    for (let i = 0; i < 6; i++) {
      if (cifrasLvl === 1 && i < 3) {
        hand.push(Math.floor(Math.random() * 15) + 1);
      } else {
        hand.push(Math.floor(Math.random() * 99) + 1);
      }
    }
    return { target, hand: shuffleArray(hand) };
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
            return { hand, steps: plans[0].map(p => p.desc), fullFormula: plans[0][2].fullExpr, tier };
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
        return { hand, steps: plans[0].map(p => p.desc), fullFormula: plans[0][2].fullExpr, tier };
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
    return { hand: fallback, steps: plans[0].map(p => p.desc), fullFormula: plans[0][2].fullExpr, tier };
  }

  function computeTileDimensions(value, allVals, tileCount) {
    const isMob = window.innerWidth <= 900;
    const isShort = window.innerHeight <= 720;
    const isSix = tileCount > 4;
    const mag = Math.abs(value);
    const maxMag = Math.max(...allVals.map(v => Math.abs(v)), isSix ? 99 : 9);
    const minMag = Math.min(...allVals.map(v => Math.abs(v)), 1);
    const t = Math.abs(maxMag - minMag) < 1e-6
      ? 0.5
      : Math.max(0, Math.min(1, Math.sqrt(Math.max(0, (mag - minMag) / (maxMag - minMag)))));

    const baseW = isSix
      ? (isMob ? 54 : (isShort ? 58 : 66))
      : (isMob ? 58 : (isShort ? 62 : 72));
    const spanW = isSix
      ? (isMob ? 22 : (isShort ? 24 : 30))
      : (isMob ? 28 : (isShort ? 32 : 40));
    const w = Math.round(baseW + t * spanW);
    const h = Math.round(baseW + t * (spanW - 2));
    const font = Math.round((isSix ? (isMob ? 15 : 18) : (isMob ? 17 : 20)) + t * (isMob ? 7 : 10));
    return { w, h, font };
  }

  /* =========================================================
     PARSER SEGURO Y CONSUMO DE FICHAS PARA MODO EXPRESIÓN DIRECTA
     ========================================================= */
  function analyzeFormulaText(rawText, handArr) {
    const cleaned = (rawText || '')
      .replace(/[×xX]/g, '*')
      .replace(/[÷:]/g, '/')
      .replace(/[−–—]/g, '-')
      .replace(/,/g, '.')
      .trim();

    const pool = handArr.map((val, idx) => ({ idx, val: Number(val), used: false }));
    const extraNumbers = [];

    const numMatches = cleaned.match(/\d+(?:\.\d+)?/g) || [];
    numMatches.forEach(tok => {
      const num = Number(tok);
      const slot = pool.find(item => !item.used && Math.abs(item.val - num) < 1e-7);
      if (slot) {
        slot.used = true;
      } else {
        extraNumbers.push(tok);
      }
    });

    const usedCount = pool.filter(p => p.used).length;
    const allUsed = usedCount === handArr.length && extraNumbers.length === 0;

    if (!cleaned) {
      return { cleaned, pool, extraNumbers, usedCount, allUsed: false, value: null, error: null };
    }

    if (!/^[0-9+\-*/().\s]+$/.test(cleaned)) {
      return { cleaned, pool, extraNumbers, usedCount, allUsed, value: null, error: "Usa solo números, +, −, ×, ÷ y paréntesis" };
    }

    if (/\d\s+\d/.test(cleaned) || /\d\s*\(/.test(cleaned) || /\)\s*\d/.test(cleaned) || /\)\s*\(/.test(cleaned)) {
      return { cleaned, pool, extraNumbers, usedCount, allUsed, value: null, error: "Falta un operador (+, −, ×, ÷) entre términos" };
    }

    const tokens = [];
    let i = 0;
    while (i < cleaned.length) {
      const ch = cleaned[i];
      if (/\s/.test(ch)) { i++; continue; }
      if (/[0-9.]/.test(ch)) {
        let j = i;
        while (j < cleaned.length && /[0-9.]/.test(cleaned[j])) j++;
        const rawNum = cleaned.slice(i, j);
        if ((rawNum.match(/\./g) || []).length > 1 || rawNum === '.') {
          return { cleaned, pool, extraNumbers, usedCount, allUsed, value: null, error: "Número mal formado" };
        }
        tokens.push({ type: 'num', val: parseFloat(rawNum) });
        i = j;
        continue;
      }
      if ('+-*/()'.includes(ch)) {
        tokens.push({ type: 'op', val: ch });
        i++;
        continue;
      }
      i++;
    }

    let pos = 0;
    let divZero = false;

    function parseExpr() {
      let left = parseTerm();
      if (left === null) return null;
      while (pos < tokens.length && tokens[pos].type === 'op' && (tokens[pos].val === '+' || tokens[pos].val === '-')) {
        const op = tokens[pos++].val;
        const right = parseTerm();
        if (right === null) return null;
        left = op === '+' ? left + right : left - right;
      }
      return left;
    }

    function parseTerm() {
      let left = parseUnary();
      if (left === null) return null;
      while (pos < tokens.length && tokens[pos].type === 'op' && (tokens[pos].val === '*' || tokens[pos].val === '/')) {
        const op = tokens[pos++].val;
        const right = parseUnary();
        if (right === null) return null;
        if (op === '*') left = left * right;
        else {
          if (Math.abs(right) < 1e-9) { divZero = true; return null; }
          left = left / right;
        }
      }
      return left;
    }

    function parseUnary() {
      if (pos < tokens.length && tokens[pos].type === 'op' && (tokens[pos].val === '+' || tokens[pos].val === '-')) {
        const op = tokens[pos++].val;
        const inner = parseUnary();
        if (inner === null) return null;
        return op === '-' ? -inner : inner;
      }
      return parsePrimary();
    }

    function parsePrimary() {
      if (pos >= tokens.length) return null;
      const tok = tokens[pos];
      if (tok.type === 'num') {
        pos++;
        return tok.val;
      }
      if (tok.type === 'op' && tok.val === '(') {
        pos++;
        const inner = parseExpr();
        if (inner === null || pos >= tokens.length || tokens[pos].type !== 'op' || tokens[pos].val !== ')') {
          return null;
        }
        pos++;
        return inner;
      }
      return null;
    }

    const val = parseExpr();
    if (divZero) {
      return { cleaned, pool, extraNumbers, usedCount, allUsed, value: null, error: "División por cero" };
    }
    if (val === null || pos !== tokens.length || !Number.isFinite(val)) {
      return { cleaned, pool, extraNumbers, usedCount, allUsed, value: null, error: "Expresión incompleta" };
    }

    return { cleaned, pool, extraNumbers, usedCount, allUsed, value: val, error: null };
  }

  let uidCounter = 1;
  let initialHand = [6, 4, 1, 1];
  let solutionSteps = [];
  let canonicalFormula = "(6 × 4) × 1 × 1";
  let tiles = [];
  let firstUid = null;
  let selectedOp = null;
  let history = [];
  let roundCompleted = false;
  let surrendered = false;
  let isPracticeRetry = false; // repetir una mano no vuelve a puntuar
  let pendingAdvance = null;   // 'academy' o 'cifras': reto terminado sin avanzar
  let modeBeforeCustom = null; // para no perder la racha al volver de Mano Propia
  let revealedLesson = -1;     // lección cuya solución se ha mostrado: no puntúa
  let isDeadEnd = false;
  let lastSpawnedUid = null;
  let activeHint = null;
  let hintCycleIdx = 0;

  // Sistema de temporizador unificado con cuenta atrás desde 10s
  let roundStartTime = Date.now();
  let timerInterval = null;
  let lastCountdownSecond = null;
  let roundTransitionId = 0;
  let timeoutHandledForRound = -1;
  let pendingLevelUp = null;
  let isAdvancingRound = false;
  let victoryOverlayTimer = null;
  let victoryOverlayShownRound = -1;
  let victoryOverlayScheduledRound = -1;

  function showVictoryOverlayWhenReady(delay = 260) {
    const expectedRound = roundTransitionId;
    const overlay = document.getElementById('victory-overlay');

    // Una sola programación y una sola aparición de resultados por ronda.
    if (
      !overlay ||
      victoryOverlayShownRound === expectedRound ||
      victoryOverlayScheduledRound === expectedRound ||
      overlay.style.display === 'flex'
    ) return;

    victoryOverlayScheduledRound = expectedRound;
    victoryOverlayTimer = setTimeout(() => {
      victoryOverlayTimer = null;
      if (victoryOverlayScheduledRound === expectedRound) {
        victoryOverlayScheduledRound = -1;
      }
      if (
        expectedRound !== roundTransitionId ||
        !roundCompleted ||
        victoryOverlayShownRound === expectedRound
      ) return;

      const title = document.getElementById('victory-title');
      // Evita acumular avisos y deja el botón con una única acción clara.
      document.querySelectorAll('.levelup-inline-note').forEach(el => el.remove());
      if (pendingLevelUp) {
        const note = document.createElement('div');
        note.className = 'levelup-inline-note';
        note.textContent = `🎉 ¡Nivel ${pendingLevelUp.level} alcanzado!`;
        title.insertAdjacentElement('afterend', note);
        pendingLevelUp = null;
      }
      setNotebookOpen(false);
      victoryOverlayShownRound = expectedRound;
      overlay.style.display = 'flex';
    }, delay);
  }

  const isUntimedLearningMode = () =>
    profile.mode === 'academy' || profile.mode === 'formula' || profile.mode === 'variable' || isCustomHandMode;

  function getElapsedSeconds() {
    return Math.max(0, Math.floor((Date.now() - roundStartTime) / 1000));
  }

  function hideFinalCountdown() {
    const ov = document.getElementById('final-countdown-overlay');
    const pill = document.getElementById('timer-pill');
    if (ov) ov.classList.remove('active');
    if (pill) pill.classList.remove('critical-pulse');
    lastCountdownSecond = null;
  }

  function stopRoundTimer() {
    if (timerInterval) {
      clearInterval(timerInterval);
      timerInterval = null;
    }
    hideFinalCountdown();
  }

  let pausedAt = null;
  const isProfileOpen = () => ['pet-profile-modal', 'profile-modal']
    .some(id => document.getElementById(id).classList.contains('show'));

  function syncTimerPause() {
    if (isProfileOpen()) {
      if (pausedAt === null) {
        pausedAt = Date.now();
        stopSurpriseRushMusic();
      }
    } else if (pausedAt !== null) {
      roundStartTime += Date.now() - pausedAt;
      pausedAt = null;
      if (isSurpriseChallenge && timerInterval) startSurpriseRushMusic();
    }
  }
  const pauseObserver = new MutationObserver(syncTimerPause);
  ['pet-profile-modal', 'profile-modal'].forEach(id =>
    pauseObserver.observe(document.getElementById(id), { attributes: true, attributeFilter: ['class'] }));

  function updateTimerHUD() {
    if (pausedAt !== null) return;
    const pill = document.getElementById('timer-pill');
    const val = document.getElementById('timer-val');
    const cdOverlay = document.getElementById('final-countdown-overlay');
    const cdNum = document.getElementById('final-countdown-num');
    if (!pill || !val) return;
    if (isUntimedLearningMode()) {
      hideFinalCountdown();
      return;
    }

    const elapsed = getElapsedSeconds();
    const totalLimit = isSurpriseChallenge
      ? SURPRISE_SECONDS
      : (profile.mode === 'cifras' ? CIFRAS_SECONDS : CLASSIC_SECONDS);
    const remaining = Math.max(0, totalLimit - elapsed);

    val.textContent = remaining + "s";
    pill.classList.remove('warn', 'danger', 'surprise-mode', 'critical-pulse');

    // Cuenta atrás visual desde 10s estilo EquilibraX
    if (remaining <= 10 && remaining > 0 && !roundCompleted && !surrendered) {
      pill.classList.add('critical-pulse');
      if (cdOverlay && cdNum) {
        cdOverlay.classList.add('active');
        if (lastCountdownSecond !== remaining) {
          lastCountdownSecond = remaining;
          cdNum.textContent = String(remaining);
          cdNum.classList.remove('tick-anim');
          void cdNum.offsetWidth;
          cdNum.classList.add('tick-anim');
          const pitch = remaining <= 3 ? 987.77 : 740.0;
          playTone(pitch, 'sine', 0.09, remaining <= 3 ? 0.12 : 0.075, 0);
        }
      }
    } else {
      hideFinalCountdown();
    }

    if (isSurpriseChallenge) {
      pill.classList.add('surprise-mode');
      if (remaining <= 10) pill.classList.add('danger');
      if (remaining === 0 && !roundCompleted && !surrendered && timeoutHandledForRound !== roundTransitionId) {
        timeoutHandledForRound = roundTransitionId;
        stopRoundTimer();
        stopSurpriseRushMusic();
        surrenderRound(true);
      }
    } else if (profile.mode === 'cifras') {
      if (remaining <= 10) pill.classList.add('danger');
      else if (remaining <= 25) pill.classList.add('warn');
      if (remaining === 0 && !roundCompleted && !surrendered && timeoutHandledForRound !== roundTransitionId) {
        timeoutHandledForRound = roundTransitionId;
        stopRoundTimer();
        finishCifrasRound(true);
      }
    } else {
      if (remaining <= 10) pill.classList.add('danger');
      else if (remaining <= 25) pill.classList.add('warn');
      if (remaining === 0 && !roundCompleted && !surrendered && timeoutHandledForRound !== roundTransitionId) {
        timeoutHandledForRound = roundTransitionId;
        stopRoundTimer();
        surrenderRound(true);
      }
    }
  }

  function startRoundTimer() {
    stopRoundTimer();
    pausedAt = null;
    roundStartTime = Date.now();
    if (isUntimedLearningMode()) {
      stopSurpriseRushMusic();
      return;
    }
    updateTimerHUD();
    if (isSurpriseChallenge) {
      startSurpriseRushMusic();
    } else {
      stopSurpriseRushMusic();
    }
    timerInterval = setInterval(() => {
      if (!roundCompleted && !surrendered && !isUntimedLearningMode()) {
        updateTimerHUD();
      }
    }, 200);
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

  function renderAcademyCoach() {
    const card = document.getElementById('academy-coach-card');
    const progPill = document.getElementById('academy-progress-pill');
    if (profile.mode !== 'academy') {
      card.classList.remove('visible');
      progPill.style.display = 'none';
      return;
    }

    const safeIdx = Math.min(profile.academyIdx, ACADEMY_LESSONS.length - 1);
    const lesson = ACADEMY_LESSONS[safeIdx] || ACADEMY_LESSONS[0];
    progPill.style.display = 'inline-flex';
    progPill.textContent = `Lección ${safeIdx + 1}/${ACADEMY_LESSONS.length}`;
    card.classList.add('visible');

    document.getElementById('academy-lesson-badge').textContent = `LECCIÓN ${safeIdx + 1} / ${ACADEMY_LESSONS.length}`;
    document.getElementById('academy-lesson-title').textContent = lesson.title;
    document.getElementById('academy-coach-text').textContent = lesson.tip;

    const plans = findBestPlans(tiles, currentTarget, {}, 1);
    const stepHintEl = document.getElementById('academy-step-hint');
    const plain = t => t.replace(/[()\s]/g, '');
    const onPath = history.every((h, i) => lesson.steps[i] && plain(h.desc) === plain(lesson.steps[i]));
    if (!roundCompleted && onPath && lesson.steps[history.length]) {
      stepHintEl.textContent = `👉 Paso sugerido: ${lesson.steps[history.length]}`;
    } else if (plans.length > 0 && plans[0].length > 0 && !roundCompleted) {
      const next = plans[0][0];
      stepHintEl.textContent = `👉 Paso sugerido: toca ${next.labelA}, luego ${next.sym} y luego ${next.labelB} (= ${next.resLabel})`;
    } else if (roundCompleted) {
      stepHintEl.textContent = `✅ ¡Lección completada! Avanza a la siguiente para practicar otra técnica.`;
    } else {
      stepHintEl.textContent = `↩️ Pulsa Deshacer para volver a intentarlo.`;
    }
  }

  function renderCifrasStatusBar() {
    const bar = document.getElementById('cifras-status-bar');
    if (profile.mode !== 'cifras') {
      bar.classList.remove('visible');
      return;
    }
    bar.classList.add('visible');
    document.getElementById('cifras-round-badge').textContent =
      `🔢 MAKE ??? · NIVEL ${profile.cifrasLevel} · RONDA ${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL}`;

    const bestEl = document.getElementById('cifras-best-badge');
    if (tiles.length === 1) {
      const { score, diff, isExact } = computeCifrasScore(tiles[0].value, currentTarget);
      bestEl.textContent = isExact
        ? `🎯 ¡EXACTO! (${score} pts · +50 extra)`
        : `Resultado: ${tiles[0].label} (dif. ${diff} → ${score} pts)`;
    } else {
      bestEl.textContent = `Quedan ${tiles.length} de 6 fichas por combinar`;
    }
  }

  function updateSplashProgressBadges() {
    const acadEl = document.getElementById('splash-academy-progress');
    if (acadEl) {
      if (profile.academyIdx >= ACADEMY_LESSONS.length) {
        acadEl.textContent = `✅ Completado (${ACADEMY_LESSONS.length}/${ACADEMY_LESSONS.length})`;
        acadEl.classList.add('completed');
      } else {
        acadEl.textContent = `Lección ${profile.academyIdx + 1}/${ACADEMY_LESSONS.length}`;
        acadEl.classList.remove('completed');
      }
    }
    const cifEl = document.getElementById('splash-cifras-progress');
    if (cifEl) {
      cifEl.textContent = `Ronda ${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL} · Nivel ${profile.cifrasLevel}`;
    }
  }

  function updateSplashProfilePanel() {
    const avatar = document.getElementById('splash-profile-avatar');
    const name = document.getElementById('splash-profile-name');
    if (!avatar) return;
    const level = Math.max(1, Number(profile.level) || 1);
    const aura = PET_AURA_COLORS[Math.min(5, level)] || PET_AURA_COLORS[1];
    avatar.textContent = profile.avatar || '🦊';
    avatar.style.setProperty('--pet-aura', aura.color);
    avatar.dataset.crown = level >= 5 ? 'true' : 'false';
    if (name) name.textContent = profile.profileCreated && profile.playerName ? `¡Qué bien tenerte aquí, ${profile.playerName}!` : '¡Qué bien tenerte aquí!';
  }

  function updateProfileHUD() {
    document.getElementById('player-lvl').textContent = profile.level;
    const levelGoal = pointsForNextLevel(profile.level);
    document.getElementById('xp-text').textContent = `${profile.xp}/${levelGoal}`;
    document.getElementById('xp-bar-fill').style.width = `${Math.min(100, (profile.xp / levelGoal) * 100)}%`;
    document.getElementById('streak-val').textContent = profile.streak;
    document.getElementById('rank-name').textContent = RANKS[Math.min(RANKS.length - 1, profile.level - 1)];
    updatePlayerProfileDisplay();
    updateSplashProfilePanel();
    if (document.getElementById("pet-profile-modal")?.classList.contains("show")) renderPetProfile();

    const untimed = isUntimedLearningMode();
    const timerPill = document.getElementById('timer-pill');
    const learnPill = document.getElementById('learn-pill');
    if (timerPill) timerPill.style.display = untimed ? 'none' : 'inline-flex';
    if (learnPill) learnPill.style.display = untimed ? 'inline-flex' : 'none';

    const surpriseActive = profile.mode === 'classic' && isSurpriseChallenge;
    document.body.classList.toggle('surprise-theme', surpriseActive);
    const surpriseBadge = document.getElementById('surprise-banner-hud');
    if (surpriseBadge) {
      surpriseBadge.style.display = surpriseActive ? 'inline-flex' : 'none';
    }

    const tier = getTierForLevel(profile.level);
    const chip = document.getElementById('structure-chip-hud');
    if (chip) {
      if (profile.mode === 'academy') {
        const safeIdx = Math.min(profile.academyIdx, ACADEMY_LESSONS.length - 1);
        chip.textContent = `Academia ${safeIdx + 1}/${ACADEMY_LESSONS.length} · ${ACADEMY_LESSONS[safeIdx].title}`;
      } else if (profile.mode === 'cifras') {
        chip.textContent = `MAKE ??? · Nivel ${profile.cifrasLevel} · Ronda ${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL}`;
      } else if (isCustomHandMode) {
        chip.textContent = `Mano propia · [${initialHand.join(', ')}] → ${currentTarget}`;
      } else {
        chip.textContent = `${tier.label} · ${tier.desc}`;
      }
    }

    const modeBadge = document.getElementById('mode-badge-hud');
    if (modeBadge) {
      if (isCustomHandMode) {
        modeBadge.textContent = '🛠️ MANO PROPIA';
      } else if (profile.mode === 'academy') {
        modeBadge.textContent = '🎓 ACADEMIA';
      } else if (profile.mode === 'formula') {
        modeBadge.textContent = '⌨️ EXPRESIÓN';
      } else if (profile.mode === 'cifras') {
        modeBadge.textContent = `🔢 MAKE ??? N${profile.cifrasLevel} (${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL})`;
      } else if (profile.mode === 'variable') {
        modeBadge.textContent = '🎲 VARIABLE';
      } else {
        modeBadge.textContent = `🚀 ${tier.label.toUpperCase()}`;
      }
    }

    document.getElementById('target-value-el').textContent = String(currentTarget);
    document.getElementById('target-hand-pill').textContent = initialHand.join(' · ');
    updateSplashProgressBadges();
    updateReviewButton();
    updateTimerHUD();
  }

  const PLAYER_AVATARS = ['🦊','🐼','🦉','🐱','🐸','🐯','🐰','🐵','🐶','🐻','🐧','🐢','🦁'];
  let selectedPlayerAvatar = profile.avatar || '🦊';
  let profileEditMode = false;

  function updatePlayerProfileDisplay() {
    const btn = document.getElementById('btn-player-profile');
    if (!btn) return;
    const emoji = btn.querySelector('.profile-avatar-emoji');
    if (emoji) emoji.textContent = profile.avatar || '🦊'; else btn.textContent = profile.avatar || '🦊';
    const nameEl = document.getElementById('hud-player-name');
    if (nameEl) nameEl.textContent = profile.playerName || 'Jugador';
    const level = Math.max(1, Number(profile.level) || 1);
    const aura = PET_AURA_COLORS[Math.min(5, level)] || PET_AURA_COLORS[1];
    btn.dataset.stage = level >= 5 ? 3 : level >= 3 ? 2 : 1;
    btn.style.setProperty('--pet-aura', aura.color);
    btn.dataset.crown = level >= 5 ? 'true' : 'false';
    btn.title = `${profile.playerName || 'Mi perfil'} · Nivel ${level} · Aura ${aura.name}${level >= 5 ? ' · Corona' : ''}`;
    const evolution = document.getElementById('profile-evolution');
    if (evolution) evolution.textContent = level >= 5 ? '👑 ¡Corona de maestro desbloqueada! quinta aura.' : `✨ Aura ${aura.name} · Nivel ${level}. La corona se desbloquea en el nivel 5.`;
  }

  const PET_AURA_COLORS = {
    1:{name:'Semilla',color:'#38bdf8'},
    2:{name:'Brisa',color:'#34d399'},
    3:{name:'Bosque',color:'#4ade80'},
    4:{name:'Fuego',color:'#fb923c'},
    5:{name:'Leyenda',color:'#facc15'}
  };
  function getPetAura(){ return PET_AURA_COLORS[Math.min(5,Math.max(1,profile.level))] || PET_AURA_COLORS[1]; }
  function renderPetCurriculumProgress(){
    const host=document.getElementById('pet-curriculum-progress'); if(!host) return;
    const cifraDone=Math.max(0,(profile.cifrasLevel-1)*CIFRAS_ROUNDS_PER_LEVEL+(profile.cifrasRound-1));
    const rows=[
      {name:'🎓 Academia Guiada 24',value:profile.academyIdx,total:ACADEMY_LESSONS.length,detail:profile.academyIdx>=ACADEMY_LESSONS.length?'Recorrido completado':'En curso: '+Math.min(profile.academyIdx+1,ACADEMY_LESSONS.length)+' de '+ACADEMY_LESSONS.length,extra:profile.academyIdx>=ACADEMY_LESSONS.length?'¡Completada!':'Siguiente lección'},
      {name:'🚀 Campaña clásica 24',value:Math.max(0,profile.level-1),total:20,detail:`Nivel actual ${profile.level} · progresión continua`,extra:'Campaña infinita'},
      {name:'🔢 MAKE ???',value:cifraDone,total:Math.max(CIFRAS_ROUNDS_PER_LEVEL*5,profile.cifrasLevel*CIFRAS_ROUNDS_PER_LEVEL),detail:`Nivel ${profile.cifrasLevel} · ronda ${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL}`,extra:'Retos de cifras'},
      {name:'⌨️ Expresión directa 24',value:profile.mode==='formula'?1:0,total:1,detail:profile.mode==='formula'?'Modo practicado':'Disponible para practicar',extra:'Taller simbólico'},
      {name:'🎲 Objetivo variable',value:profile.mode==='variable'?1:0,total:1,detail:profile.mode==='variable'?'Modo practicado':'Disponible para practicar',extra:'Objetivo variable'}
    ];
    host.innerHTML=rows.map(r=>{const pct=Math.max(0,Math.min(100,(r.value/Math.max(1,r.total))*100));const shown=r.total===1?(r.value?'Practicado':'—'):`${Math.min(r.value,r.total)}/${r.total}`;return `<div class="pet-course-row"><div class="pet-course-top"><span class="pet-course-name">${r.name}</span><span class="pet-course-value">${shown}</span></div><div class="pet-course-bar"><span style="width:${pct}%"></span></div><div class="pet-course-note"><span>${r.detail}</span><strong>${r.extra}</strong></div></div>`;}).join('');
  }
  function renderPetProfile(){
    const avatar=document.getElementById('pet-profile-avatar'),name=document.getElementById('pet-profile-name'),rank=document.getElementById('pet-profile-rank');
    const auraWrap=document.getElementById('pet-profile-aura-wrap');const crown=profile.level>=5;
    const stage=crown?3:profile.level>=5?2:1;const aura=getPetAura();
    if(avatar){avatar.textContent=profile.avatar||'🦊';avatar.dataset.stage=String(stage);avatar.style.textShadow=`0 0 18px ${aura.color}`;}
    if(auraWrap){auraWrap.style.setProperty('--pet-profile-aura',crown?'#facc15':aura.color);auraWrap.classList.toggle('is-master',crown);}
    if(name) name.textContent=profile.playerName||'Jugador';
    if(rank) rank.textContent=`${RANKS[Math.min(RANKS.length-1,profile.level-1)]} · Nivel ${profile.level}`;
    const levelLabel=document.getElementById('pet-level-label'),levelXp=document.getElementById('pet-level-xp'),levelFill=document.getElementById('pet-level-xp-fill');
    const goal=pointsForNextLevel(profile.level),currentXp=Math.max(0,Number(profile.xp)||0);
    if(levelLabel)levelLabel.textContent=`⭐ Nivel ${profile.level}`;
    if(levelXp)levelXp.textContent=`${currentXp} / ${goal} XP`;
    if(levelFill)levelFill.style.width=`${Math.min(100,(currentXp/Math.max(1,goal))*100)}%`;

    const evo=document.getElementById('pet-evolution-detail');
    if(evo){const auraDots=Object.entries(PET_AURA_COLORS).map(([lvl,c])=>`<span title="Nivel ${lvl}: ${c.name}" style="display:inline-block;width:12px;height:12px;border-radius:50%;margin:2px;background:${c.color};border:1px solid #ffffff88;${Number(lvl)===Math.min(5,profile.level)?'outline:2px solid white;outline-offset:2px;':''}"></span>`).join('');evo.innerHTML=`<strong>✨ Aura ${aura.name}</strong><br><span style="display:block;margin:5px 0">${auraDots}</span>${crown?'Has conseguido las 5 auras y la corona de maestro.':'Hay 5 auras, una por nivel. Al alcanzar el nivel 5 consigues también la corona de maestro.'}`;}
    const masterInfo=document.getElementById('pet-master-info');
    if(masterInfo){masterInfo.classList.toggle('is-unlocked',crown);masterInfo.innerHTML=crown?'👑 <strong>¡Corona de maestro conseguida!</strong><br>Has alcanzado el <strong>nivel 5</strong>: has conseguido la quinta aura y la corona de maestro.':'👑 <strong>Corona de maestro</strong><br>Se desbloquea al alcanzar el <strong>nivel 5</strong>. Ahora estás en el nivel <strong>'+profile.level+'</strong>. ¡Te quedan '+Math.max(0,5-profile.level)+' niveles para conseguirla!';}
    const xp=document.getElementById('pet-stat-xp'),solved=document.getElementById('pet-stat-solved'),streak=document.getElementById('pet-stat-streak');
    if(xp)xp.textContent=String(profile.xp);if(solved)solved.textContent=String(profile.solvedCount);if(streak)streak.textContent=String(profile.streak);
    renderPetCurriculumProgress();updatePlayerProfileDisplay();updateSplashProfilePanel();
  }
  function openPetProfile(){renderPetProfile();document.getElementById('pet-profile-modal').classList.add('show');}
  function closePetProfile(){document.getElementById('pet-profile-modal').classList.remove('show');}
  document.getElementById('btn-player-profile').addEventListener('click',openPetProfile);
  document.getElementById('btn-splash-edit-profile').addEventListener('click',openPetProfile);
  document.getElementById('btn-close-pet-profile').addEventListener('click',closePetProfile);
  document.getElementById('pet-profile-modal').addEventListener('click',e=>{if(e.target.id==='pet-profile-modal')closePetProfile();});
  document.getElementById('btn-edit-from-pet-profile').addEventListener('click',()=>{closePetProfile();openPlayerProfile(true);});
  document.getElementById('btn-open-profile-reset').addEventListener('click',()=>document.getElementById('pet-reset-confirm').classList.add('show'));
  document.getElementById('btn-cancel-profile-reset').addEventListener('click',()=>document.getElementById('pet-reset-confirm').classList.remove('show'));
  document.getElementById('btn-confirm-profile-reset').addEventListener('click',()=>{document.getElementById('pet-reset-confirm').classList.remove('show');closePetProfile();resetProfileToZero();});

  function openPlayerProfile(edit = true) {
    profileEditMode = edit;
    selectedPlayerAvatar = profile.avatar || '🦊';
    const input = document.getElementById('profile-name-input');
    input.value = profile.playerName || '';
    document.getElementById('profile-modal-title').textContent = profile.profileCreated ? 'Tu perfil' : '¡Crea tu perfil!';
    document.getElementById('profile-modal-copy').textContent = profile.profileCreated ? 'Puedes cambiar tu nombre o mascota cuando quieras. Tu progreso no se modifica.' : 'Elige un nombre y una mascota para acompañarte en tus retos.';
    document.getElementById('profile-save').textContent = profile.profileCreated ? 'Guardar cambios' : '¡Empezar!';
    document.getElementById('profile-cancel').style.display = profile.profileCreated ? 'block' : 'none';
    document.querySelectorAll('.avatar-choice').forEach(b => b.classList.toggle('selected', b.dataset.avatar === selectedPlayerAvatar));
    document.getElementById('profile-preview-avatar').textContent = selectedPlayerAvatar;
    updatePlayerProfileDisplay();
    document.getElementById('profile-modal').classList.add('show');
    setTimeout(() => input.focus(), 50);
  }

  document.querySelectorAll('.avatar-choice').forEach(btn => btn.addEventListener('click', () => {
    selectedPlayerAvatar = btn.dataset.avatar;
    document.querySelectorAll('.avatar-choice').forEach(b => b.classList.toggle('selected', b === btn));
    document.getElementById('profile-preview-avatar').textContent = selectedPlayerAvatar;
  }));
  document.getElementById('profile-cancel').addEventListener('click', () => document.getElementById('profile-modal').classList.remove('show'));
  document.getElementById('profile-modal').addEventListener('click', e => { if (e.target.id === 'profile-modal' && profile.profileCreated) e.currentTarget.classList.remove('show'); });
  document.getElementById('profile-name-input').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); document.getElementById('profile-save').click(); } });
  document.getElementById('profile-save').addEventListener('click', () => {
    const name = document.getElementById('profile-name-input').value.trim().slice(0,18);
    if (!name) { document.getElementById('profile-name-input').focus(); showToast('Escribe un nombre o apodo para continuar.', 'warning', 2200); return; }
    profile.playerName = name;
    profile.avatar = PLAYER_AVATARS.includes(selectedPlayerAvatar) ? selectedPlayerAvatar : '🦊';
    profile.profileCreated = true;
    saveProgress();
    updatePlayerProfileDisplay();
    updateSplashProfilePanel();
    renderPetProfile();
    document.getElementById('profile-modal').classList.remove('show');
    if (!profileEditMode) showToast(`¡Bienvenido/a, ${profile.playerName}! Tu aventura empieza ahora.`, 'success', 2600);
    else showToast('Perfil actualizado. Tu progreso sigue intacto.', 'success', 2200);
  });

  function showLevelUpAnnouncement(newLvl, skillText, customRibbon = "🏆 ¡ASCENSO DE NIVEL!", customTitle = null) {
    const overlay = document.getElementById('levelup-overlay');
    const numEl = document.getElementById('levelup-num');
    const rankEl = document.getElementById('levelup-rank');
    const skillEl = document.getElementById('levelup-skill');
    const ribbonEl = overlay.querySelector('.levelup-ribbon');
    if (!overlay) return;
    if (ribbonEl) ribbonEl.textContent = customRibbon;
    numEl.textContent = customTitle || ("NIVEL " + newLvl);
    rankEl.textContent = RANKS[Math.min(RANKS.length - 1, newLvl - 1)];
    skillEl.textContent = skillText;
    overlay.classList.add('show');
    sfx.levelUp();
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#ffffff'];
    spawnParticles(w * 0.25, h * 0.35, pal, 55, 10);
    spawnParticles(w * 0.5, h * 0.25, pal, 60, 11);
    spawnParticles(w * 0.75, h * 0.35, pal, 55, 10);
  }

  document.getElementById('btn-close-levelup').addEventListener('click', () => {
    document.getElementById('levelup-overlay').classList.remove('show');
    if (profile.mode === 'cifras' && roundCompleted) {
      startNewRound();
    }
  });

  function showAcademyCompletedModal() {
    const overlay = document.getElementById('mode-completed-overlay');
    const badge = document.getElementById('mode-completed-badge');
    if (!overlay) return;
    document.getElementById('victory-overlay').style.display = 'none';
    badge.textContent = `Lección ${ACADEMY_LESSONS.length}/${ACADEMY_LESSONS.length} · 100% superado`;
    overlay.classList.add('show');
    sfx.levelUp();
    const w = fxCanvas.width || window.innerWidth;
    const h = fxCanvas.height || window.innerHeight;
    const pal = ['#fbbf24', '#34d399', '#38bdf8', '#f472b6', '#a855f7', '#ffffff'];
    spawnParticles(w * 0.25, h * 0.35, pal, 50, 10);
    spawnParticles(w * 0.5, h * 0.25, pal, 55, 11);
    spawnParticles(w * 0.75, h * 0.35, pal, 50, 10);
  }

  function addXP(pts) {
    profile.xp += pts;
    let leveledUp = false;
    while (profile.xp >= pointsForNextLevel(profile.level)) {
      profile.xp -= pointsForNextLevel(profile.level);
      profile.level++;
      leveledUp = true;
    }
    saveProgress();
    if (leveledUp) {
      const nextTier = getTierForLevel(profile.level);
      pendingLevelUp = { level: profile.level, rank: `${nextTier.label} — ${nextTier.desc}` };
      document.getElementById('levelup-overlay')?.classList.remove('show');
    }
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
      profile.xp = Math.max(0, pointsForNextLevel(profile.level) + profile.xp - pts);
      saveProgress();
      updateProfileHUD();
      return true;
    }
    return false;
  }

  function resetProfileToZero() {
    profile = {
      xp: 0,
      level: 1,
      streak: 0,
      mode: profile.mode,
      solvedCount: 0,
      academyIdx: 0,
      cifrasRound: 1,
      cifrasLevel: 1,
      cifrasBestScore: 0,
      playerName: profile.playerName,
      avatar: profile.avatar,
      profileCreated: profile.profileCreated,
      review: []
    };
    usedSignatures.clear();
    revealedLesson = -1;
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    document.body.classList.remove('surprise-theme');
    levelGamesPlayed = {};
    surpriseTargetGameByLevel = {};
    surpriseTriggeredInLevel = {};
    saveProgress();
    updateProfileHUD();
    startNewRound();
    showToast("↺ Perfil reiniciado: empiezas desde Nivel 1 con 0 XP", 'neutral', 2400);
  }

  function startNewRound() {
    roundTransitionId++;
    isPracticeRetry = false;
    pendingAdvance = null;
    timeoutHandledForRound = -1;
    pendingLevelUp = null;
    roundCompleted = true;
    surrendered = true;
    roundStartTime = Date.now();
    if (victoryOverlayTimer !== null) {
      clearTimeout(victoryOverlayTimer);
      victoryOverlayTimer = null;
    }
    victoryOverlayScheduledRound = -1;
    victoryOverlayShownRound = -1;
    stopRoundTimer();
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('levelup-overlay').classList.remove('show');
    document.getElementById('mode-completed-overlay').classList.remove('show');
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();

    if (isCustomHandMode) {
      isPracticeRetry = true; // Mano Propia es solo práctica: no puntúa
      currentTarget = customHandData.target;
      initialHand = [...customHandData.hand];
      const plans = findBestPlans(
        initialHand.map((v, idx) => ({ uid: idx, value: Number(v), label: String(v), expr: String(v), origin: 'base' })),
        currentTarget,
        {},
        3
      );
      solutionSteps = plans.length > 0 ? plans[0].map(p => p.desc) : [];
      canonicalFormula = plans.length > 0 ? plans[0][plans[0].length - 1].fullExpr : initialHand.join(' + ');
      resetCurrentHand(true);
      return;
    }

    if (profile.mode === 'academy') {
      if (profile.academyIdx >= ACADEMY_LESSONS.length) {
        roundCompleted = true;
        surrendered = false;
        isDeadEnd = false;
        updateProfileHUD();
        showAcademyCompletedModal();
        return;
      }
      const lesson = ACADEMY_LESSONS[profile.academyIdx] || ACADEMY_LESSONS[0];
      isPracticeRetry = revealedLesson === profile.academyIdx;
      currentTarget = lesson.target;
      initialHand = [...lesson.hand];
      solutionSteps = [...lesson.steps];
      canonicalFormula = lesson.formula || lesson.steps[lesson.steps.length - 1].split('=')[0].trim();
      resetCurrentHand(true);
      return;
    }

    if (profile.mode === 'cifras') {
      const cifrasData = generateCifrasRound(profile.cifrasLevel);
      currentTarget = cifrasData.target;
      initialHand = cifrasData.hand;
      solutionSteps = [];
      canonicalFormula = "";
      resetCurrentHand(true);
      return;
    }

    if (profile.mode === 'classic') {
      const lvl = profile.level;
      const completedInLevel = levelGamesPlayed[lvl] || 0;
      const targetGame = getSurpriseTargetForLevel(lvl);
      if (!surpriseTriggeredInLevel[lvl] && completedInLevel >= targetGame) {
        isSurpriseChallenge = true;
        surpriseTriggeredInLevel[lvl] = true;
        sfx.merge();
        showToast("⚡ ¡PARTIDA SORPRESA! Resuélvela en ≤ 20s y gana 100 PTS", 'lesson', 3200);
      }
    }

    currentTarget = chooseTargetForMode();
    const generated = generateProgressiveHand(profile.level, currentTarget);
    initialHand = generated.hand;
    solutionSteps = generated.steps;
    canonicalFormula = generated.fullFormula || generated.steps[generated.steps.length - 1];
    resetCurrentHand(true);
  }

  function resetCurrentHand(isFreshRound = false) {
    if (!isFreshRound && !roundCompleted && !surrendered && history.length > 0 && !isUntimedLearningMode()) {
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

    const fInput = document.getElementById('formula-input');
    fInput.value = '';
    fInput.className = 'formula-input';

    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('victory-strategy').style.display = 'none';
    const retryResetBtn = document.getElementById('btn-retry-hand');
    if (retryResetBtn) retryResetBtn.style.display = 'none';
    document.querySelectorAll('.levelup-inline-note').forEach(el => el.remove());
    document.getElementById('btn-undo').disabled = true;

    if (isDirectEntryMode()) {
      setStatus(`Escribe la expresión con las 4 fichas para obtener ${currentTarget}`);
    } else if (profile.mode === 'cifras') {
      setStatus(`Usa las 6 fichas para acercarte lo máximo posible a ${currentTarget}`);
    } else {
      setStatus("1º Elige una ficha · Teclado: su número y + − * /");
    }

    updateProfileHUD();
    renderAll();

    if (isDirectEntryMode() && !isSplashOpen()) {
      setTimeout(() => fInput.focus(), 60);
    }
    if (isFreshRound && !isSplashOpen()) startRoundTimer();
  }

  function evaluateDeadEndState() {
    if (roundCompleted || surrendered || tiles.length <= 1 || isDirectEntryMode() || profile.mode === 'cifras') {
      isDeadEnd = false;
      return;
    }
    isDeadEnd = !hasAnySolution(tiles, currentTarget);
  }

  function undoStep() {
    if (history.length === 0 || roundCompleted || surrendered || isDirectEntryMode()) return;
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
    const hintCost = isCustomHandMode ? 0 : HINT_COST; // gratis en Mano Propia

    if (profile.mode === 'cifras') {
      const totalPoints = totalProgressXP();
      if (!activeHint) {
        if (totalPoints < hintCost) {
          sfx.error();
          showToast(`⚠️ Necesitas al menos ${HINT_COST} puntos para pedir una pista`, 'penalty', 2600);
          return;
        }
        spendXP(hintCost);
        showToast("💡 Pista activada", 'penalty', 2000);
      }
      const bestPlan = findClosestCifrasPlan(tiles, currentTarget);
      const hb = document.getElementById('hint-banner');
      if (bestPlan && bestPlan.bestPath && bestPlan.bestPath.length > 0) {
        const next = bestPlan.bestPath[0];
        activeHint = { uidA: next.uidA, uidB: next.uidB, op: next.op };
        const diffTxt = bestPlan.bestDiff < EPS ? 'llega exacto' : `acerca a ${formatNumber(bestPlan.bestVal)}`;
        hb.textContent = `💡 Prueba: ${next.labelA} ${next.sym} ${next.labelB} (= ${next.resLabel}) · ${diffTxt}`;
        hb.classList.add('visible');
        sfx.hint();
        renderAll();
      }
      return;
    }

    const plans = findBestPlans(tiles, currentTarget, {}, 8);

    if (isDirectEntryMode()) {
      const totalPoints = totalProgressXP();
      if (!activeHint) {
        if (totalPoints < hintCost) {
          sfx.error();
          showToast(`⚠️ Necesitas al menos ${HINT_COST} puntos para pedir una pista`, 'penalty', 2600);
          return;
        }
        spendXP(hintCost);
    if (!isCustomHandMode) { addToReview('Usó una pista'); saveProgress(); updateReviewButton(); }
        showToast("💡 Pista activada", 'penalty', 2000);
      }
      const hb = document.getElementById('hint-banner');
      if (plans.length > 0) {
        const firstStep = plans[0][0];
        activeHint = { uidA: firstStep.uidA, uidB: firstStep.uidB, op: firstStep.op };
        hb.textContent = `💡 Empieza combinando: (${firstStep.labelA} ${firstStep.sym} ${firstStep.labelB})`;
        hb.classList.add('visible');
        sfx.hint();
      }
      return;
    }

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

    const totalPoints = totalProgressXP();
    if (totalPoints < hintCost) {
      sfx.error();
      showToast(`⚠️ Necesitas al menos ${HINT_COST} puntos para pedir una pista`, 'penalty', 2600);
      return;
    }

    spendXP(hintCost);
    if (!isCustomHandMode) { addToReview('Usó una pista'); saveProgress(); updateReviewButton(); }
    showToast("💡 Pista activada", 'penalty', 2000);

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
    setStatus(`💡 Pista: toca ${nextStep.labelA}, luego ${nextStep.sym} y luego ${nextStep.labelB}`, "op");
    renderAll();
  }

  /* =========================================================
     EVALUACIÓN Y CIERRE DE RONDA EN MAKE ???
     ========================================================= */
  function finishCifrasRound(byTimeout = false) {
    if (roundCompleted || surrendered) return;
    stopRoundTimer();
    clearHint();
    roundCompleted = true;
    firstUid = null;
    selectedOp = null;

    const usedAllSix = tiles.length === 1;
    let userVal = null;
    let earned = 0;
    let diff = null;
    let isExact = false;

    if (usedAllSix) {
      userVal = tiles[0].value;
      const res = computeCifrasScore(userVal, currentTarget);
      earned = res.score;
      diff = res.diff;
      isExact = res.isExact;
    } else {
      earned = 0;
    }

    const bestMachine = findClosestCifrasPlan(
      initialHand.map((v, idx) => ({ uid: idx, value: Number(v), label: String(v), expr: String(v), origin: 'base' })),
      currentTarget
    );

    if (isPracticeRetry) {
      earned = 0;
    } else if (earned > 0) {
      profile.streak++;
      profile.solvedCount++;
      addXP(earned);
    } else {
      profile.streak = 0;
      saveProgress();
    }

    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const clusterRect = document.getElementById('play-cluster').getBoundingClientRect();
    const cx = clusterRect.left - stageRect.left + clusterRect.width / 2;
    const cy = clusterRect.top - stageRect.top + clusterRect.height / 2;

    if (isExact) {
      sfx.jackpot();
      triggerExactFireworksShow();
      showToast("🎆 ¡NÚMERO EXACTO! +50 PTS EXTRA DE BONIFICACIÓN", 'lesson', 3400);
    } else if (earned >= 70) {
      sfx.win();
      spawnParticles(cx - 60, cy, ['#34d399', '#fbbf24', '#38bdf8', '#ffffff'], 45, 9);
      spawnParticles(cx + 60, cy, ['#34d399', '#fbbf24', '#f472b6', '#ffffff'], 45, 9);
    } else if (earned === 0) {
      sfx.surrender();
    } else {
      sfx.win();
    }

    const modal = document.getElementById('victory-modal');
    modal.style.borderColor = isExact
      ? '#fbbf24'
      : (earned > 0 ? 'rgba(251, 191, 36, 0.6)' : 'rgba(244, 63, 94, 0.65)');

    const stars = !usedAllSix
      ? '⏳'
      : (isExact ? '🎆🎯⭐⭐⭐' : (earned >= 80 ? '⭐⭐⭐' : (earned >= 50 ? '⭐⭐' : (earned > 0 ? '⭐' : '📊'))));
    document.getElementById('victory-icon').textContent = stars;

    if (!usedAllSix) {
      document.getElementById('victory-title').textContent = byTimeout
        ? `Tiempo agotado · Faltaron ${tiles.length - 1} fichas por usar`
        : `Debes usar las 6 fichas (quedan ${tiles.length})`;
    } else if (isExact) {
      document.getElementById('victory-title').textContent = '🎆 ¡NÚMERO EXACTO! (100 + 50 EXTRA = 150 PTS)';
    } else {
      document.getElementById('victory-title').textContent = `Aproximación a ${diff} del objetivo`;
    }

    const solEl = document.getElementById('victory-sol');
    solEl.style.color = isExact ? '#fde047' : (earned > 0 ? '#34d399' : '#fda4af');
    solEl.style.fontSize = '1.15rem';

    const machineExpr = bestMachine && bestMachine.bestPath.length > 0
      ? `${bestMachine.bestPath[bestMachine.bestPath.length - 1].fullExpr} = ${formatNumber(bestMachine.bestVal)}`
      : '';

    if (usedAllSix) {
      solEl.innerHTML = `${tiles[0].expr} = <strong>${formatNumber(userVal)}</strong> (Meta: ${currentTarget})` +
        (machineExpr && !isExact ? `<br><span style="font-size:0.82rem; color:#93c5fd;">Mejor opción posible: ${machineExpr}</span>` : '');
    } else {
      solEl.innerHTML = `No combinaste las 6 fichas a tiempo (0 pts)` +
        (machineExpr ? `<br><span style="font-size:0.82rem; color:#93c5fd;">Mejor opción posible: ${machineExpr}</span>` : '');
    }

    document.getElementById('victory-expr').textContent =
      `MAKE ??? · Nivel ${profile.cifrasLevel} · Ronda ${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL}`;
    document.getElementById('vic-stat1-lbl').textContent = 'Distancia:';
    document.getElementById('vic-steps').textContent = usedAllSix ? String(diff) : 'Incompleto';
    document.getElementById('vic-stat2-lbl').textContent = 'Puntuación:';
    document.getElementById('vic-xp').textContent = isPracticeRetry ? '0 pts (práctica)' : (isExact ? `+${earned} pts (+50)` : `+${earned} pts`);
    document.getElementById('vic-stat3-lbl').textContent = 'Ronda:';
    document.getElementById('vic-streak').textContent = `${profile.cifrasRound}/${CIFRAS_ROUNDS_PER_LEVEL}`;

    pendingAdvance = 'cifras';
    document.getElementById('btn-continue').textContent = profile.cifrasRound >= CIFRAS_ROUNDS_PER_LEVEL
      ? 'Completar nivel ➔'
      : `Siguiente Ronda (${profile.cifrasRound + 1}/${CIFRAS_ROUNDS_PER_LEVEL}) ➔`;
    const retryCifrasBtn = document.getElementById('btn-retry-hand');
    if (retryCifrasBtn) retryCifrasBtn.style.display = isExact ? 'none' : 'flex';

    renderAll();
    showVictoryOverlayWhenReady(240);
  }

  function updateReviewButton() {
    const badge = document.getElementById('splash-review-count');
    badge.textContent = `📌 ${profile.review.length} para repasar`;
    badge.style.display = profile.review.length ? 'inline-block' : 'none';
  }

  function addToReview(reason) {
    const key = x => `${[...x.hand].sort().join(',')}>${x.target}`;
    const item = { hand: initialHand.map(Number), target: currentTarget, reason };
    profile.review = [item, ...profile.review.filter(x => key(x) !== key(item))].slice(0, 20);
  }

  function renderReview() {
    const list = document.getElementById('review-list');
    list.innerHTML = '';
    if (!profile.review.length) list.textContent = 'Todavía no hay manos para repasar.';
    profile.review.forEach((item, idx) => {
      const row = document.createElement('div');
      row.className = 'review-row';
      row.innerHTML = `<div class="review-info">${item.hand.join(' · ')} → ${item.target}<small></small></div><button type="button" class="btn-primary">Practicar</button><button type="button">Quitar</button>`;
      row.querySelector('small').textContent = item.reason || '';
      const [play, remove] = row.querySelectorAll('button');
      play.addEventListener('click', () => {
        document.getElementById('custom-modal').style.display = 'none';
        loadCustomHand([...item.hand], item.target);
      });
      remove.addEventListener('click', () => {
        profile.review.splice(idx, 1);
        saveProgress();
        updateReviewButton();
        renderReview();
      });
      list.appendChild(row);
    });
  }

  // Explica la idea de la solución a partir de sus pasos ("a op b = r")
  function describeStrategy(steps, target) {
    const parsed = steps.map(t => t.replace(/[()]/g, '').match(/^(\S+) ([+−×÷]) (\S+) = (\S+)$/)).filter(Boolean)
      .map(m => ({ a: m[1], op: m[2], b: m[3], res: m[4] }));
    const goal = String(target);
    let k = parsed.length - 1;
    while (k >= 0 && !(parsed[k].res === goal && parsed[k].a !== goal && parsed[k].b !== goal)) k--;
    if (k < 0) return '';
    const { a, op, b } = parsed[k];
    let text = {
      '×': `Busca dos factores de ${goal}: ${a} y ${b}.`,
      '+': `Busca dos sumandos que den ${goal}: ${a} y ${b}.`,
      '−': `Pásate de ${goal} y resta: ${a} − ${b}.`,
      '÷': `Busca una división que dé ${goal}: ${a} ÷ ${b}.`
    }[op];
    const earlier = parsed.slice(0, k);
    [a, b].forEach(v => {
      const i = earlier.findIndex(p => p.res === v);
      if (i >= 0) {
        const p = earlier.splice(i, 1)[0];
        text += ` El ${v} sale de ${p.a} ${p.op} ${p.b}.`;
      }
    });
    if (op === '÷' && b.includes('/')) text += ' Dividir entre una fracción menor que 1 hace crecer el número.';
    if (k < parsed.length - 1) text += ' Después usa las fichas que sobran sin cambiar el resultado.';
    return text;
  }

  function surrenderRound(byTimeout = false) {
    if (roundCompleted || surrendered) return;
    if (profile.mode === 'cifras') {
      finishCifrasRound(byTimeout);
      return;
    }

    stopRoundTimer();
    stopSurpriseRushMusic();
    clearHint();
    surrendered = true;
    roundCompleted = true;
    isDeadEnd = false;
    if (!isCustomHandMode) {
      profile.streak = 0;
      addToReview(byTimeout ? 'Se agotó el tiempo' : 'Pidió la solución');
    }
    saveProgress();
    firstUid = null;
    selectedOp = null;
    updateProfileHUD();
    sfx.surrender();
    setStatus(byTimeout ? "⏱️ ¡Tiempo agotado! — solución revelada" : "🏳️ Solución completa revelada en el cuaderno", "warn");

    history = solutionSteps.map(s => ({ snapshot: [], desc: s, formula: s }));
    document.getElementById('btn-undo').disabled = true;
    renderAll();

    const modal = document.getElementById('victory-modal');
    modal.style.borderColor = 'rgba(244, 63, 94, 0.65)';
    document.getElementById('victory-icon').textContent = byTimeout ? '⏱️' : '📖';
    document.getElementById('victory-title').textContent = byTimeout
      ? (isSurpriseChallenge ? '¡Tiempo Agotado en la Partida Sorpresa!' : 'Tiempo Agotado · Solución')
      : 'Solución Guiada (0 pts)';
    const solEl = document.getElementById('victory-sol');
    solEl.style.color = '#fde047';
    solEl.style.fontSize = '1.12rem';
    // En el resultado mostramos solo la expresión final, igual que al completar
    // el reto. Los pasos detallados ya están disponibles en el cuaderno lateral.
    const finalExpression = canonicalFormula || initialHand.join(' + ');
    solEl.textContent = `${finalExpression} = ${currentTarget}`;
    const strategyEl = document.getElementById('victory-strategy');
    const strategy = describeStrategy(solutionSteps, currentTarget);
    strategyEl.textContent = strategy ? `🧠 Estrategia: ${strategy}` : '';
    strategyEl.style.display = strategy ? 'block' : 'none';
    document.getElementById('victory-expr').textContent = `Mano inicial: ${initialHand.join(' · ')} → Objetivo ${currentTarget}`;
    document.getElementById('vic-stat1-lbl').textContent = 'Pasos:';
    document.getElementById('vic-steps').textContent = String(solutionSteps.length);
    document.getElementById('vic-stat2-lbl').textContent = 'Puntuación:';
    document.getElementById('vic-xp').textContent = '0 pts';
    document.getElementById('vic-stat3-lbl').textContent = 'Racha:';
    document.getElementById('vic-streak').textContent = '0';
    document.getElementById('btn-continue').textContent = profile.mode === 'academy'
      ? 'Repetir lección ➔'
      : 'Siguiente Reto ➔';
    const retrySurrBtn = document.getElementById('btn-retry-hand');
    if (retrySurrBtn) retrySurrBtn.style.display = profile.mode === 'academy' ? 'none' : 'flex';

    if (profile.mode === 'academy') revealedLesson = profile.academyIdx;
    setNotebookOpen(false);
    showVictoryOverlayWhenReady(260);
  }

  function submitFormulaExpression() {
    if (!isDirectEntryMode() || roundCompleted || surrendered) return;
    const fInput = document.getElementById('formula-input');
    const analysis = analyzeFormulaText(fInput.value, initialHand);

    if (!analysis.cleaned) {
      sfx.error();
      setStatus("✍️ Escribe primero tu expresión usando las 4 fichas", "warn");
      fInput.focus();
      return;
    }

    if (analysis.extraNumbers.length > 0) {
      sfx.error();
      setStatus(`⚠️ Número no disponible en tus fichas: ${analysis.extraNumbers.join(', ')}`, "warn");
      fInput.classList.add('invalid-warn');
      return;
    }

    if (analysis.usedCount < initialHand.length) {
      const missing = analysis.pool.filter(p => !p.used).map(p => p.val);
      sfx.error();
      setStatus(`⚠️ Te faltan fichas por usar: ${missing.join(' , ')}`, "warn");
      fInput.classList.add('invalid-warn');
      return;
    }

    if (analysis.error !== null || analysis.value === null) {
      sfx.error();
      setStatus(`⚠️ ${analysis.error || 'Revisa los paréntesis u operadores'}`, "warn");
      fInput.classList.add('invalid-warn');
      return;
    }

    if (Math.abs(analysis.value - currentTarget) >= EPS) {
      sfx.error();
      setStatus(`❌ Tu expresión da ${formatNumber(analysis.value)}, pero el objetivo es ${currentTarget}`, "warn");
      fInput.classList.add('invalid-warn');
      return;
    }

    roundCompleted = true;
    isDeadEnd = false;
    if (!isPracticeRetry) {
      profile.streak++;
      profile.solvedCount++;
    }
    if (profile.mode === 'academy') pendingAdvance = 'academy';

    const prettyExpr = analysis.cleaned
      .replace(/\*/g, '×')
      .replace(/\//g, '÷')
      .replace(/-/g, '−');
    const formulaDesc = `${prettyExpr} = ${currentTarget}`;

    history = [{
      snapshot: [],
      desc: formulaDesc,
      formula: `Fichas: ${initialHand.join(' · ')}`
    }];

    const earned = isPracticeRetry ? 0 : 60;
    addXP(earned);
    sfx.win();
    setStatus(`🎉 ¡Exacto! ${formulaDesc}`);

    const stageRect = document.getElementById('stage').getBoundingClientRect();
    const clusterRect = document.getElementById('play-cluster').getBoundingClientRect();
    const cx = clusterRect.left - stageRect.left + clusterRect.width / 2;
    const cy = clusterRect.top - stageRect.top + clusterRect.height / 2;
    spawnParticles(cx - 70, cy, ['#34d399', '#fbbf24', '#38bdf8', '#ffffff'], 45, 9);
    spawnParticles(cx + 70, cy, ['#34d399', '#fbbf24', '#f472b6', '#ffffff'], 45, 9);

    const modal = document.getElementById('victory-modal');
    modal.style.borderColor = 'rgba(52, 211, 153, 0.55)';
    document.getElementById('victory-icon').textContent = '⭐⭐⭐';
    document.getElementById('victory-title').textContent = '¡Concepto Dominado!';
    const solEl = document.getElementById('victory-sol');
    solEl.style.color = '#34d399';
    solEl.style.fontSize = formulaDesc.length > 22 ? '1.22rem' : '1.52rem';
    solEl.textContent = formulaDesc;
    document.getElementById('victory-expr').textContent = `Mano inicial: ${initialHand.join(' · ')} · Resueltas: ${profile.solvedCount}`;
    document.getElementById('vic-stat1-lbl').textContent = 'Ritmo:';
    document.getElementById('vic-steps').textContent = 'Sin reloj';
    document.getElementById('vic-stat2-lbl').textContent = 'Aprendizaje:';
    document.getElementById('vic-xp').textContent = isPracticeRetry ? '0 XP (práctica)' : `+${earned} XP`;
    document.getElementById('vic-stat3-lbl').textContent = 'Racha:';
    document.getElementById('vic-streak').textContent = String(profile.streak);
    document.getElementById('btn-continue').textContent = 'Siguiente Reto ➔';

    renderAll();
    showVictoryOverlayWhenReady(350);
  }

  function insertFormulaToken(tok) {
    if (!isDirectEntryMode() || roundCompleted || surrendered) return;
    const fInput = document.getElementById('formula-input');
    const start = fInput.selectionStart ?? fInput.value.length;
    const end = fInput.selectionEnd ?? fInput.value.length;
    const val = fInput.value;
    fInput.value = val.slice(0, start) + tok + val.slice(end);
    const nextPos = start + tok.length;
    fInput.focus();
    fInput.setSelectionRange(nextPos, nextPos);
    sfx.pop();
    renderAll();
  }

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
      tiles.forEach((t, i) => {
        if (i === idxA) nextTiles.push(mergedTile);
        else if (i !== idxB) nextTiles.push(t);
      });

      tiles = nextTiles;
      firstUid = null;
      selectedOp = null;
      sfx.merge();

      if (typeof impactX === 'number' && typeof impactY === 'number') {
        const isWinNow = tiles.length === 1 && Math.abs(tiles[0].value - currentTarget) < EPS;
        const burstColors = isWinNow
          ? ['#34d399', '#fbbf24', '#38bdf8', '#ffffff']
          : ['#fde047', '#38bdf8', '#ffffff'];
        spawnParticles(impactX, impactY, burstColors, isWinNow ? 42 : 20, isWinNow ? 8 : 5);
      }

      if (tiles.length === 1) {
        if (profile.mode === 'cifras') {
          finishCifrasRound(false);
          return;
        }

        if (Math.abs(tiles[0].value - currentTarget) < EPS) {
          stopRoundTimer();
          stopSurpriseRushMusic();
          roundCompleted = true;
          isDeadEnd = false;
          if (!isPracticeRetry) {
            profile.streak++;
            profile.solvedCount++;
          }
          if (profile.mode === 'classic' && !isPracticeRetry) {
            levelGamesPlayed[profile.level] = (levelGamesPlayed[profile.level] || 0) + 1;
          }

          const untimed = isUntimedLearningMode();
          const exactElapsedMs = Date.now() - roundStartTime;
          const elapsedSec = getElapsedSeconds();
          const wonSurprise = isSurpriseChallenge && exactElapsedMs <= (SURPRISE_SECONDS * 1000 + 500);
          const baseScore = Math.max(10, 60 - elapsedSec);
          const earned = isPracticeRetry
            ? 0
            : (wonSurprise ? 100 : (untimed ? 60 : baseScore));

          addXP(earned);
          sfx.win();

          const fullFormula = `${tiles[0].expr} = ${currentTarget}`;
          setStatus(`🎉 ¡Objetivo ${currentTarget} conseguido! ${fullFormula}`);

          const stageRect = document.getElementById('stage').getBoundingClientRect();
          const clusterRect = document.getElementById('play-cluster').getBoundingClientRect();
          const cx = clusterRect.left - stageRect.left + clusterRect.width / 2;
          const cy = clusterRect.top - stageRect.top + clusterRect.height / 2;
          spawnParticles(cx - 70, cy, ['#34d399', '#fbbf24', '#38bdf8', '#ffffff'], 45, 9);
          spawnParticles(cx + 70, cy, ['#34d399', '#fbbf24', '#f472b6', '#ffffff'], 45, 9);

          const modal = document.getElementById('victory-modal');
          modal.style.borderColor = 'rgba(52, 211, 153, 0.55)';
          const stars = (untimed || wonSurprise) ? '⭐⭐⭐' : (earned >= 40 ? '⭐⭐⭐' : (earned >= 20 ? '⭐⭐' : '⭐'));
          document.getElementById('victory-icon').textContent = stars;
          document.getElementById('victory-title').textContent = wonSurprise
            ? '⚡ ¡Partida Sorpresa Superada! (+100 PTS)'
            : (profile.mode === 'academy'
              ? `¡Lección ${profile.academyIdx + 1}/${ACADEMY_LESSONS.length} Superada!`
              : (untimed ? '¡Concepto Dominado!' : '¡Objetivo Alcanzado!'));
          const solEl = document.getElementById('victory-sol');
          solEl.style.color = '#34d399';
          solEl.style.fontSize = fullFormula.length > 22 ? '1.22rem' : '1.52rem';
          solEl.textContent = fullFormula;
          document.getElementById('victory-expr').textContent = `Mano inicial: ${initialHand.join(' · ')} · Resueltas: ${profile.solvedCount}`;

          if (untimed) {
            document.getElementById('vic-stat1-lbl').textContent = 'Ritmo:';
            document.getElementById('vic-steps').textContent = 'Sin reloj';
            document.getElementById('vic-stat2-lbl').textContent = 'Aprendizaje:';
            document.getElementById('vic-xp').textContent = isPracticeRetry ? '0 XP (práctica)' : `+${earned} XP`;
          } else {
            document.getElementById('vic-stat1-lbl').textContent = 'Tiempo:';
            document.getElementById('vic-steps').textContent = `${elapsedSec}s`;
            document.getElementById('vic-stat2-lbl').textContent = 'Puntuación:';
            document.getElementById('vic-xp').textContent = `${earned} pts`;
          }
          document.getElementById('vic-stat3-lbl').textContent = 'Racha:';
          document.getElementById('vic-streak').textContent = String(profile.streak);

          const isLastAcademy = profile.mode === 'academy' && profile.academyIdx === ACADEMY_LESSONS.length - 1;
          if (isLastAcademy) {
            profile.academyIdx++;
            saveProgress();
            updateProfileHUD();
            renderAll();
            setTimeout(() => {
              showAcademyCompletedModal();
            }, 350);
            return;
          }

          if (profile.mode === 'academy') pendingAdvance = 'academy';
          document.getElementById('btn-continue').textContent =
            (profile.mode === 'academy' ? 'Siguiente Lección ➔' : 'Siguiente Reto ➔');

          showVictoryOverlayWhenReady(350);
        } else {
          isDeadEnd = true;
          sfx.error();
          setStatus(`Quedó ${tiles[0].label} (≠ ${currentTarget}) — pulsa ↩️ Deshacer`, "warn");
        }
      } else {
        evaluateDeadEndState();
        if (isDeadEnd) {
          sfx.error();
          setStatus(`⚠️ Sin combinación posible hacia ${currentTarget} — pulsa ↩️ Deshacer`, "warn");
        } else {
          setStatus(`${desc} · Selecciona la siguiente ficha`);
        }
      }

      renderAll();
    });
  }

  function handleTileClick(uid) {
    if (roundCompleted || surrendered || isDirectEntryMode()) return;
    if (firstUid === uid) {
      firstUid = null;
      selectedOp = null;
      sfx.pop();
      setStatus("1º Toca una ficha");
      renderAll();
      return;
    }

    if (firstUid === null || selectedOp === null) {
      firstUid = uid;
      selectedOp = null;
      const t = tiles.find(x => x.uid === uid);
      sfx.select();
      setStatus(`Ficha [${t.label}] elegida · 2º Pulsa un operador (+, −, ×, ÷)`);
      renderAll();
      return;
    }

    executeMerge(firstUid, uid, selectedOp);
  }

  function handleOperatorClick(op) {
    if (roundCompleted || surrendered || firstUid === null || isDirectEntryMode()) return;
    selectedOp = (selectedOp === op) ? null : op;
    const t = tiles.find(x => x.uid === firstUid);
    const opSym = { '+': '+', '-': '−', '*': '×', '/': '÷' }[op];
    sfx.select();
    if (selectedOp) {
      setStatus(`${t.label} ${opSym} [ ? ] · 3º Toca la segunda ficha`, "op");
    } else {
      setStatus(`Ficha [${t.label}] elegida · 2º Pulsa un operador`);
    }
    renderAll();
  }

  function renderNotebook() {
    const list = document.getElementById('notebook-list');
    list.innerHTML = '';
    document.getElementById('move-count-badge').textContent = `${history.length} ${history.length === 1 ? 'paso' : 'pasos'}`;

    const initCard = document.createElement('div');
    initCard.className = 'log-item';
    initCard.innerHTML = `<div class="log-meta">Mano inicial · Objetivo ${currentTarget}</div><div class="log-math">${initialHand.join(' · ')}</div>`;
    list.appendChild(initCard);

    history.forEach((step, idx) => {
      const card = document.createElement('div');
      const isWinStep = roundCompleted && !surrendered && idx === history.length - 1;
      card.className = 'log-item ' + (isWinStep ? 'win-step' : (surrendered ? 'surrender-step' : 'active'));
      card.innerHTML = `<div class="log-meta">${surrendered ? 'Solución paso ' : 'Paso '}${idx + 1}</div><div class="log-math">${step.desc}</div><div class="log-formula">${step.formula}</div>`;
      list.appendChild(card);
    });

    list.scrollTop = list.scrollHeight;
  }

  function renderPreview() {
    const slotA = document.getElementById('slot-a');
    const slotOp = document.getElementById('slot-op');
    const slotB = document.getElementById('slot-b');

    if (isDirectEntryMode()) {
      slotA.className = 'expr-slot filled-num';
      slotA.textContent = `Fichas: ${initialHand.join(' · ')}`;
      slotOp.style.color = '#fbbf24';
      slotOp.textContent = '→';
      slotB.className = 'expr-slot filled-op';
      slotB.textContent = `Meta = ${currentTarget}`;
      return;
    }

    if (firstUid === null) {
      slotA.className = 'expr-slot awaiting';
      slotA.textContent = '1º Ficha';
      slotOp.style.color = '#64748b';
      slotOp.textContent = '·';
      slotB.className = 'expr-slot';
      slotB.textContent = 'Operación';
      return;
    }

    const tA = tiles.find(t => t.uid === firstUid);
    slotA.className = 'expr-slot filled-num';
    slotA.textContent = tA ? tA.label : '?';

    if (!selectedOp) {
      slotOp.style.color = '#fbbf24';
      slotOp.textContent = '2º';
      slotB.className = 'expr-slot awaiting';
      slotB.textContent = '+ − × ÷';
    } else {
      const opSym = { '+': '+', '-': '−', '*': '×', '/': '÷' }[selectedOp];
      slotOp.style.color = '#fbbf24';
      slotOp.textContent = opSym;
      slotB.className = 'expr-slot awaiting';
      slotB.textContent = '3º Ficha';
    }
  }

  // Fichas 1-9: su propio número. Resultados (24, 1/3, -4...): una letra.
  function getTileKeys() {
    const letters = 'abcdefg';
    let next = 0;
    return tiles.map(t => /^[1-9]$/.test(t.label) ? t.label : letters[next++]);
  }

  function pressTileKey(key) {
    const keys = getTileKeys();
    const found = tiles.filter((_, i) => keys[i] === key);
    if (!found.length) return false;
    const pick = firstUid !== null && selectedOp !== null
      ? (found.find(t => t.uid !== firstUid) || found[0])
      : found[(found.findIndex(t => t.uid === firstUid) + 1) % found.length];
    handleTileClick(pick.uid);
    return true;
  }

  function renderAll() {
    const isFormula = isDirectEntryMode();
    const isVariable = profile.mode === 'variable';
    const isCifras = profile.mode === 'cifras';
    const fInput = document.getElementById('formula-input');
    const formulaAnalysis = isFormula ? analyzeFormulaText(fInput.value, initialHand) : null;

    document.getElementById('formula-box').classList.toggle('visible', isFormula);
    document.getElementById('ops-strip').style.display = isFormula ? 'none' : 'flex';
    document.getElementById('variable-input-switch').classList.toggle('visible', isVariable);
    document.getElementById('btn-variable-tiles').classList.toggle('active', variableInputMode === 'tiles');
    document.getElementById('btn-variable-direct').classList.toggle('active', variableInputMode === 'direct');
    document.getElementById('btn-variable-tiles').setAttribute('aria-pressed', String(variableInputMode === 'tiles'));
    document.getElementById('btn-variable-direct').setAttribute('aria-pressed', String(variableInputMode === 'direct'));

    const surrenderBtn = document.getElementById('btn-surrender');
    const cifrasSubmitBtn = document.getElementById('btn-cifras-submit');
    document.getElementById('btn-next').style.display = profile.mode === 'academy' ? 'none' : 'inline-flex';
    surrenderBtn.style.display = isCifras ? 'none' : 'inline-flex';
    cifrasSubmitBtn.style.display = isCifras ? 'inline-flex' : 'none';
    cifrasSubmitBtn.disabled = roundCompleted || surrendered;

    renderAcademyCoach();
    renderCifrasStatusBar();

    const row = document.getElementById('tiles-row');
    const focusedUid = row.contains(document.activeElement) ? document.activeElement.dataset.uid : null;
    const tileKeys = getTileKeys();
    row.innerHTML = '';
    row.classList.remove('grid-6', 'single-center');
    if (tiles.length === 1) {
      row.classList.add('single-center');
    } else if (tiles.length > 4) {
      row.classList.add('grid-6');
    }

    const allVals = tiles.map(t => t.value);
    const isWinSingle = !isFormula && tiles.length === 1 && Math.abs(tiles[0].value - currentTarget) < EPS;

    tiles.forEach((tile, idx) => {
      const dims = computeTileDimensions(tile.value, allVals, tiles.length);
      const wrap = document.createElement('div');
      wrap.className = 'tile-wrap';

      const isUsedInFormula = isFormula && formulaAnalysis && formulaAnalysis.pool[idx] && formulaAnalysis.pool[idx].used;
      if (isUsedInFormula) {
        wrap.classList.add('used-off');
      }

      const btn = document.createElement('button');
      btn.type = 'button';
      let cls = 'num-tile ';
      if (isWinSingle) cls += 'tile-win24 ';
      else if (tile.value < 0) cls += 'tile-neg ';
      else if (tile.origin === 'merged') cls += 'tile-merged ';
      else cls += 'tile-base ';

      if (Math.abs(tile.value - Math.round(tile.value)) > 1e-6) {
        cls += 'tile-frac ';
      }

      const isHintTile = activeHint && (tile.uid === activeHint.uidA || tile.uid === activeHint.uidB);
      if (!isFormula) {
        if (tile.uid === firstUid) cls += 'selected ';
        else if (firstUid !== null && selectedOp !== null) cls += 'candidate-second ';
        if (isHintTile) cls += 'hint-target ';
      }

      if (tile.uid === lastSpawnedUid) cls += 'tile-spawn ';

      btn.className = cls.trim();
      btn.dataset.uid = String(tile.uid);
      btn.style.width = dims.w + 'px';
      btn.style.height = dims.h + 'px';
      btn.style.fontSize = dims.font + 'px';
      btn.textContent = tile.label;
      if (!isFormula) btn.setAttribute('aria-label', `Ficha ${tile.label}, tecla ${tileKeys[idx].toUpperCase()}`);

      if (isFormula) {
        btn.title = isUsedInFormula ? 'Ficha ya usada en tu expresión' : `Pulsa para insertar ${tile.label}`;
        btn.addEventListener('click', () => {
          if (!isUsedInFormula) insertFormulaToken(String(tile.label));
        });
      } else {
        btn.addEventListener('click', () => handleTileClick(tile.uid));
      }

      const tag = document.createElement('div');
      tag.className = 'tile-tag' + (isHintTile ? ' hint-tag' : (isUsedInFormula ? ' used-tag' : (tile.origin === 'merged' ? ' expr-tag' : '')));
      if (isFormula) {
        tag.textContent = isUsedInFormula ? '✓ usada' : '';
      } else if (isHintTile) {
        tag.textContent = tile.uid === activeHint.uidA ? '1º pista' : '2º pista';
      } else {
        const letter = /^[a-g]$/.test(tileKeys[idx]) && tiles.length > 1 ? `${tileKeys[idx].toUpperCase()} · ` : '';
        tag.textContent = tile.origin === 'merged' ? letter + tile.expr : letter.replace(' · ', '');
      }

      wrap.appendChild(btn);
      if (tag.textContent) wrap.appendChild(tag);
      row.appendChild(wrap);
    });

    lastSpawnedUid = null;
    if (focusedUid) (row.querySelector(`[data-uid="${focusedUid}"]`) || row.querySelector('button'))?.focus();

    if (isFormula && formulaAnalysis) {
      const tilesStatusEl = document.getElementById('formula-tiles-status');
      const evalEl = document.getElementById('formula-eval-val');

      if (formulaAnalysis.extraNumbers.length > 0) {
        tilesStatusEl.style.color = '#fda4af';
        tilesStatusEl.textContent = `⚠️ Número ajeno: ${formulaAnalysis.extraNumbers.join(', ')}`;
      } else {
        tilesStatusEl.style.color = formulaAnalysis.allUsed ? '#6ee7b7' : '#cbd5e1';
        tilesStatusEl.textContent = `Fichas usadas: ${formulaAnalysis.usedCount} / ${initialHand.length}`;
      }

      fInput.classList.remove('valid-ready', 'invalid-warn');
      evalEl.classList.remove('match', 'err');

      if (!formulaAnalysis.cleaned) {
        evalEl.textContent = 'Resultado: —';
      } else if (formulaAnalysis.error) {
        evalEl.classList.add('err');
        evalEl.textContent = formulaAnalysis.error;
      } else if (formulaAnalysis.value !== null) {
        const isMatch = Math.abs(formulaAnalysis.value - currentTarget) < EPS && formulaAnalysis.allUsed;
        evalEl.textContent = `Resultado: ${formatNumber(formulaAnalysis.value)}`;
        if (isMatch) {
          evalEl.classList.add('match');
          fInput.classList.add('valid-ready');
        } else if (formulaAnalysis.extraNumbers.length > 0) {
          fInput.classList.add('invalid-warn');
        }
      }
    }

    const cluster = document.getElementById('play-cluster');
    const undoBtn = document.getElementById('btn-undo');
    cluster.classList.toggle('dead-end', isDeadEnd && !roundCompleted && !surrendered);
    undoBtn.classList.toggle('urgent', isDeadEnd && history.length > 0 && !roundCompleted && !surrendered);

    document.querySelectorAll('.op-btn').forEach(b => {
      const op = b.dataset.op;
      b.disabled = roundCompleted || surrendered || firstUid === null;
      b.classList.toggle('active', selectedOp === op);
      b.classList.toggle('hint-op', Boolean(activeHint && activeHint.op === op && firstUid !== null));
    });

    const hintBtn = document.getElementById('btn-hint');
    hintBtn.disabled = roundCompleted || surrendered || tiles.length <= 1;
    surrenderBtn.disabled = roundCompleted || surrendered;

    renderPreview();
    renderNotebook();
  }

  /* =========================================================
     NAVEGACIÓN DE PORTADA Y MANO PROPIA
     ========================================================= */
  function isSplashOpen() {
    return !document.getElementById('splash-screen').classList.contains('hidden');
  }

  function renderSplashPhaseStrip() {
    // La dificultad inicial ya no es seleccionable por el alumno.
    const strip = document.getElementById('splash-phase-strip');
    if (strip) strip.remove();
  }

  function openSplashScreen() {
    // Salir al menú no permite repetir (y volver a puntuar) un reto terminado.
    if (pendingAdvance === 'academy') {
      profile.academyIdx = Math.min(ACADEMY_LESSONS.length, profile.academyIdx + 1);
    } else if (pendingAdvance === 'cifras') {
      if (profile.cifrasRound >= CIFRAS_ROUNDS_PER_LEVEL) {
        profile.cifrasLevel++;
        profile.cifrasRound = 1;
      } else {
        profile.cifrasRound++;
      }
    }
    if (pendingAdvance) { pendingAdvance = null; saveProgress(); }
    roundTransitionId++;
    timeoutHandledForRound = -1;
    if (victoryOverlayTimer !== null) {
      clearTimeout(victoryOverlayTimer);
      victoryOverlayTimer = null;
    }
    victoryOverlayScheduledRound = -1;
    victoryOverlayShownRound = -1;
    stopRoundTimer();
    stopSurpriseRushMusic();
    document.getElementById('victory-overlay').style.display = 'none';
    document.getElementById('mode-completed-overlay').classList.remove('show');
    renderSplashPhaseStrip();
    updateSplashProgressBadges();
    document.getElementById('splash-screen').classList.remove('hidden');
    sfx.pop();
  }

  function startFromSplash(chosenMode) {
    if (chosenMode === 'custom') {
      openCustomHandBuilder();
      return;
    }
    const modeChanged = (isCustomHandMode ? modeBeforeCustom : profile.mode) !== chosenMode;
    if (chosenMode === 'variable' && profile.mode !== 'variable') variableInputMode = 'tiles';
    isCustomHandMode = false;
    profile.mode = chosenMode;
    if (modeChanged) {
      profile.streak = 0;
    }
    saveProgress();
    document.getElementById('splash-screen').classList.add('hidden');
    // La entrada al modo no debe emitir un pitido de selección de interfaz.
    startNewRound();
  }

  function previewCustomHand() {
    const nums = [1, 2, 3, 4].map(i => {
      const el=document.getElementById('cust-n'+i);
      const raw=parseInt(el.value,10);
      const v=Math.max(1,Math.min(9,Number.isFinite(raw)?raw:1));
      el.value=v; el.min=1; el.max=9;
      return v;
    });
    const targetEl=document.getElementById('cust-target');
    const tgt=Math.max(1,Math.min(100,parseInt(targetEl.value,10)||24));
    targetEl.value=tgt;
    const prevEq=document.getElementById('custom-preview-eq');
    const prevSt=document.getElementById('custom-preview-status');
    const applyBtn=document.getElementById('btn-apply-custom');
    prevEq.textContent=`[${nums.join(', ')}] → ${tgt}`;
    const plans=findBestPlans(nums.map((v,idx)=>({uid:idx,value:v,label:String(v),expr:String(v),origin:'base'})),tgt,{},1);
    if(plans.length>0){
      prevSt.style.color='#34d399';
      prevSt.textContent='✅ Es posible';
      applyBtn.disabled=false;
    }else{
      prevSt.style.color='#fb7185';
      prevSt.textContent='⚠️ No es posible';
      applyBtn.disabled=true;
    }
  }

  function generateRandomCustomHand(){
    let chosen=null;
    for(let attempt=0;attempt<500;attempt++){
      const nums=Array.from({length:4},()=>Math.floor(Math.random()*9)+1);
      const target=Math.floor(Math.random()*40)+1;
      const plans=findBestPlans(nums.map((v,idx)=>({uid:idx,value:v,label:String(v),expr:String(v),origin:'base'})),target,{},1);
      if(plans.length){chosen={nums,target};break;}
    }
    if(!chosen){
      // Alternativa segura, siempre resoluble sin mostrar la operación.
      chosen={nums:[2,3,4,6],target:24};
    }
    chosen.nums.forEach((v,i)=>document.getElementById('cust-n'+(i+1)).value=v);
    document.getElementById('cust-target').value=chosen.target;
    previewCustomHand();
  }

  function openCustomHandBuilder() {
    document.getElementById('cust-n1').value = customHandData.hand[0];
    document.getElementById('cust-n2').value = customHandData.hand[1];
    document.getElementById('cust-n3').value = customHandData.hand[2];
    document.getElementById('cust-n4').value = customHandData.hand[3];
    document.getElementById('cust-target').value = customHandData.target;
    previewCustomHand();
    renderReview();
    document.getElementById('custom-modal').style.display = 'flex';
  }

  ['cust-n1', 'cust-n2', 'cust-n3', 'cust-n4', 'cust-target'].forEach(id => {
    document.getElementById(id).addEventListener('input', previewCustomHand);
  });

  document.getElementById('btn-random-custom').addEventListener('click', generateRandomCustomHand);

  document.getElementById('btn-close-custom').addEventListener('click', () => {
    document.getElementById('custom-modal').style.display = 'none';
  });

  document.getElementById('btn-apply-custom').addEventListener('click', () => {
    const nums = [1, 2, 3, 4].map(i => Math.max(1, Math.min(9, parseInt(document.getElementById('cust-n' + i).value, 10) || 1)));
    const tgt = Math.max(1, Math.min(100, parseInt(document.getElementById('cust-target').value, 10) || 24));
    loadCustomHand(nums, tgt);
  });

  function loadCustomHand(nums, tgt) {
    customHandData = { hand: nums, target: tgt };
    if (!isCustomHandMode) modeBeforeCustom = profile.mode;
    isCustomHandMode = true;
    profile.mode = 'classic';
    document.getElementById('custom-modal').style.display = 'none';
    document.getElementById('splash-screen').classList.add('hidden');
    sfx.merge();
    startNewRound();
    showToast('🛠️ Mano propia cargada. ¡A por el reto!');
  }

  function setVariableInputMode(nextMode) {
    if (profile.mode !== 'variable' || !['tiles', 'direct'].includes(nextMode)) return;
    if (variableInputMode === nextMode) return;
    variableInputMode = nextMode;
    firstUid = null;
    selectedOp = null;
    activeHint = null;
    clearHint();
    if (nextMode === 'direct') {
      setStatus(`Escribe la expresión con las 4 fichas para obtener ${currentTarget}`);
    } else {
      setStatus('1º Elige una ficha · Teclado: su número y + − * /');
    }
    renderAll();
    if (nextMode === 'direct') {
      const input = document.getElementById('formula-input');
      setTimeout(() => input.focus(), 40);
    }
  }
  document.querySelectorAll('[data-variable-input]').forEach(btn => {
    btn.addEventListener('click', () => setVariableInputMode(btn.dataset.variableInput));
  });

  document.querySelectorAll('[data-splash-mode]').forEach(card => {
    card.addEventListener('click', () => startFromSplash(card.dataset.splashMode));
    card.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        startFromSplash(card.dataset.splashMode);
      }
    });
  });

  document.getElementById('btn-restart-academy').addEventListener('click', () => {
    document.getElementById('mode-completed-overlay').classList.remove('show');
    profile.mode = 'academy';
    profile.academyIdx = 0;
    saveProgress();
    document.getElementById('splash-screen').classList.add('hidden');
    startNewRound();
    showToast("🔄 Academia Guiada reiniciada desde la Lección 1/8");
  });

  document.getElementById('btn-back-lobby-completed').addEventListener('click', openSplashScreen);

  document.querySelectorAll('.op-btn').forEach(btn => {
    btn.addEventListener('click', () => handleOperatorClick(btn.dataset.op));
  });

  const fInputEl = document.getElementById('formula-input');
  fInputEl.addEventListener('input', () => renderAll());
  fInputEl.addEventListener('keydown', e => {
    if (e.key === 'Enter') {
      e.preventDefault();
      if (roundCompleted) {
        startNewRound();
      } else {
        submitFormulaExpression();
      }
    }
  });

  document.getElementById('btn-check-formula').addEventListener('click', submitFormulaExpression);
  document.querySelectorAll('[data-fkey]').forEach(btn => {
    btn.addEventListener('click', () => insertFormulaToken(btn.dataset.fkey));
  });
  document.getElementById('btn-fkey-back').addEventListener('click', () => {
    if (roundCompleted || surrendered) return;
    fInputEl.value = fInputEl.value.slice(0, -1);
    fInputEl.focus();
    sfx.pop();
    renderAll();
  });
  document.getElementById('btn-fkey-clear').addEventListener('click', () => {
    if (roundCompleted || surrendered) return;
    fInputEl.value = '';
    fInputEl.focus();
    sfx.pop();
    renderAll();
  });

  document.getElementById('btn-home').addEventListener('click', openSplashScreen);
  document.getElementById('btn-undo').addEventListener('click', undoStep);
  document.getElementById('btn-hint').addEventListener('click', requestHint);
  document.getElementById('btn-surrender').addEventListener('click', () => surrenderRound(false));
  document.getElementById('btn-cifras-submit').addEventListener('click', () => finishCifrasRound(false));
  document.getElementById('btn-next').addEventListener('click', () => {
    if (roundCompleted || surrendered || isAdvancingRound) return;
    isAdvancingRound = true;
    setTimeout(() => { isAdvancingRound = false; }, 650);
    if (profile.mode === 'academy') {
      return; // en la Academia no se pueden saltar lecciones
    }
    if (history.length > 0 && !isUntimedLearningMode()) {
      profile.streak = 0;
      saveProgress();
    }
    startNewRound();
  });
  document.getElementById('btn-retry-hand').addEventListener('click', () => {
    roundTransitionId++;
    timeoutHandledForRound = -1;
    if (victoryOverlayTimer !== null) {
      clearTimeout(victoryOverlayTimer);
      victoryOverlayTimer = null;
    }
    victoryOverlayScheduledRound = -1;
    victoryOverlayShownRound = -1;
    isSurpriseChallenge = false;
    stopSurpriseRushMusic();
    isPracticeRetry = true;
    resetCurrentHand(true);
    showToast('🔄 Misma mano para practicar (ya no puntúa)', 'neutral', 2200);
  });

  document.getElementById('btn-continue').addEventListener('click', () => {
    if (isAdvancingRound || (!roundCompleted && !surrendered)) return;
    isAdvancingRound = true;
    document.getElementById('btn-continue').disabled = true;
    document.getElementById('victory-overlay').style.display = 'none';
    setTimeout(() => {
      isAdvancingRound = false;
      const continueBtn = document.getElementById('btn-continue');
      if (continueBtn) continueBtn.disabled = false;
    }, 900);
    if (isCustomHandMode) {
      openCustomHandBuilder();
      return;
    }
    if (profile.mode === 'cifras') {
      if (profile.cifrasRound >= CIFRAS_ROUNDS_PER_LEVEL) {
        profile.cifrasLevel++;
        profile.cifrasRound = 1;
        saveProgress();
        document.getElementById('victory-overlay').style.display = 'none';
        pendingAdvance = null;
        updateProfileHUD();
        showLevelUpAnnouncement(
          profile.cifrasLevel,
          `${CIFRAS_ROUNDS_PER_LEVEL} nuevos retos disponibles.`,
          "🎉 ¡NUEVO NIVEL!",
          `NIVEL ${profile.cifrasLevel}`
        );
        const levelRank = document.getElementById('levelup-rank');
        if (levelRank) levelRank.textContent = 'MAKE ???';
        return;
      } else {
        profile.cifrasRound++;
        saveProgress();
        startNewRound();
        return;
      }
    }
    if (profile.mode === 'academy' && !surrendered) {
      profile.academyIdx++;
      saveProgress();
      updateProfileHUD();
      if (profile.academyIdx >= ACADEMY_LESSONS.length) {
        showAcademyCompletedModal();
        return;
      }
    }
    startNewRound();
  });

  document.getElementById('btn-sound').addEventListener('click', () => {
    soundEnabled = !soundEnabled;
    document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
    if (!soundEnabled) {
      stopSurpriseRushMusic();
    } else if (isSurpriseChallenge && !roundCompleted && !surrendered) {
      startSurpriseRushMusic();
    }
  });

  function setNotebookOpen(openState) {
    const panel = document.getElementById('notebook-panel');
    const backdrop = document.getElementById('notebook-backdrop');
    if (panel) panel.classList.toggle('open', openState);
    if (backdrop) backdrop.classList.toggle('open', openState);
  }

  document.getElementById('btn-notebook-toggle').addEventListener('click', (e) => {
    e.stopPropagation();
    const isOpen = document.getElementById('notebook-panel').classList.contains('open');
    setNotebookOpen(!isOpen);
  });
  document.getElementById('btn-close-notebook').addEventListener('click', () => {
    setNotebookOpen(false);
  });
  document.getElementById('notebook-backdrop').addEventListener('click', () => {
    setNotebookOpen(false);
  });
  document.addEventListener('pointerdown', (e) => {
    const panel = document.getElementById('notebook-panel');
    const toggleBtn = document.getElementById('btn-notebook-toggle');
    if (!panel || !panel.classList.contains('open')) return;
    if (panel.contains(e.target) || (toggleBtn && toggleBtn.contains(e.target))) return;
    setNotebookOpen(false);
  });

  function checkResponsive() {
    const isMob = window.innerWidth <= 900;
    document.getElementById('btn-close-notebook').style.display = isMob ? 'flex' : 'none';
    if (!isMob) setNotebookOpen(false);
    renderAll();
  }
  window.addEventListener('resize', checkResponsive);

  window.addEventListener('keydown', e => {
    if (isProfileOpen()) return; // con el perfil abierto no se juega
    if (e.key === 'Enter' && e.repeat) { e.preventDefault(); return; }
    if (e.key === 'Enter') {
      const levelUpOverlay = document.getElementById('levelup-overlay');
      const modeCompOverlay = document.getElementById('mode-completed-overlay');
      const vicOverlay = document.getElementById('victory-overlay');
      if (levelUpOverlay && levelUpOverlay.classList.contains('show')) {
        e.preventDefault();
        document.getElementById('btn-close-levelup').click();
        return;
      }
      if (modeCompOverlay && modeCompOverlay.classList.contains('show')) {
        e.preventDefault();
        document.getElementById('btn-restart-academy').click();
        return;
      }
      if ((roundCompleted || surrendered) && vicOverlay && vicOverlay.style.display === 'flex') {
        // Si con Tab se ha elegido un botón del resultado, Enter pulsa ese botón
        if (vicOverlay.contains(document.activeElement)) return;
        e.preventDefault();
        e.stopPropagation();
        if (document.activeElement && typeof document.activeElement.blur === 'function') {
          document.activeElement.blur();
        }
        document.getElementById('btn-continue').click();
        return;
      }
    }
    if (document.activeElement && document.activeElement.tagName === 'INPUT') return;
    if (isSplashOpen()) return;
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); undoStep(); }
    else if (e.key === '+' || e.key === '-') { e.preventDefault(); handleOperatorClick(e.key); }
    else if (e.key === '*' || e.key.toLowerCase() === 'x') { e.preventDefault(); handleOperatorClick('*'); }
    else if (e.key === '/') { e.preventDefault(); handleOperatorClick('/'); }
    else if (e.key === 'Backspace') { e.preventDefault(); undoStep(); }
    else if (!e.ctrlKey && !e.metaKey && !e.altKey && /^[1-9a-g]$/i.test(e.key)) {
      if (pressTileKey(e.key.toLowerCase())) e.preventDefault();
    }
    else if (e.key.toLowerCase() === 'h') requestHint();
    else if (e.key.toLowerCase() === 's') {
      if (!roundCompleted && !surrendered && !isAdvancingRound) surrenderRound(false);
    }
    else if (e.key.toLowerCase() === 'n') {
      if (!roundCompleted && !surrendered && !isAdvancingRound) {
        document.getElementById('btn-next').click();
      }
    }
  });

  renderSplashPhaseStrip();
  updateProfileHUD();
  checkResponsive();
  if (!profile.profileCreated) openPlayerProfile(false);
})();
</script>
</body>
</html>
"""

components.html(html_code, height=820, scrolling=False)
