import os
import glob
import logging
from pwnagotchi import plugins
from flask import make_response, jsonify

HANDSHAKE_DIR = '/home/pi/handshakes'
POTFILE = os.path.join(HANDSHAKE_DIR, 'wpa-sec.cracked.potfile')

DASHBOARD_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SilkDash :: Hallownest Network</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700&family=Cinzel:wght@400;700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&display=swap');

:root {
  --void: #06060e;
  --deep: #0a0b16;
  --bone: #d4c8b0;
  --bone-dim: #8a7f6e;
  --silk: #e8dcc8;
  --soul: #b8d4e3;
  --soul-glow: rgba(184,212,227,0.4);
  --hornet-red: #c94a3f;
  --hornet-bright: #e85d3a;
  --silk-thread: #e8a045;
  --gold: #f0c760;
  --geo: #d4aa40;
  --lifeblood: #3a8ec9;
  --panel-bg: rgba(16,17,31,0.85);
  --panel-border: rgba(212,200,176,0.12);
}

* { margin: 0; padding: 0; box-sizing: border-box; }
html { scroll-behavior: smooth; }

body {
  background: var(--void);
  color: var(--bone);
  font-family: 'Cormorant Garamond', serif;
  min-height: 100vh;
  overflow-x: hidden;
}

.bg-layer { position: fixed; top: 0; left: 0; right: 0; bottom: 0; pointer-events: none; z-index: 0; }
.bg-cavern {
  background:
    radial-gradient(ellipse 120% 60% at 50% 110%, rgba(42,31,61,0.3) 0%, transparent 70%),
    radial-gradient(ellipse 80% 40% at 20% 0%, rgba(30,20,50,0.4) 0%, transparent 60%),
    radial-gradient(ellipse 60% 30% at 85% 20%, rgba(201,74,63,0.06) 0%, transparent 50%),
    linear-gradient(180deg, var(--void) 0%, var(--deep) 30%, #0d0e1a 70%, var(--void) 100%);
}
.bg-threads {
  background:
    repeating-linear-gradient(105deg, transparent, transparent 80px, rgba(232,160,69,0.03) 80px, rgba(232,160,69,0.03) 81px),
    repeating-linear-gradient(75deg, transparent, transparent 120px, rgba(232,160,69,0.02) 120px, rgba(232,160,69,0.02) 121px);
  animation: thread-drift 60s linear infinite;
}
@keyframes thread-drift { 0% { background-position: 0 0, 0 0; } 100% { background-position: 81px 40px, -121px 60px; } }
.bg-vignette { background: radial-gradient(ellipse 70% 60% at 50% 50%, transparent 30%, rgba(6,6,14,0.7) 100%); }

#particles { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: 1; pointer-events: none; }
.container { max-width: 1200px; margin: 0 auto; padding: 0 24px; position: relative; z-index: 10; }

/* Loading */
.loading-screen {
  position: fixed; top: 0; left: 0; right: 0; bottom: 0;
  background: var(--void); z-index: 9999;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  transition: opacity 0.8s ease, visibility 0.8s ease;
}
.loading-screen.hidden { opacity: 0; visibility: hidden; }
.loading-text {
  font-family: 'Cinzel Decorative', serif; color: var(--bone-dim);
  font-size: 0.9em; margin-top: 20px; letter-spacing: 4px;
  animation: fade-pulse 2s ease-in-out infinite;
}
@keyframes fade-pulse { 0%, 100% { opacity: 0.4; } 50% { opacity: 1; } }
.pixel-knight-load { image-rendering: pixelated; width: 64px; height: 64px; animation: mask-float 2s ease-in-out infinite; }
@keyframes mask-float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }

/* Hero */
.hero { text-align: center; padding: 50px 0 20px; position: relative; }
.hero-title {
  font-family: 'Cinzel Decorative', serif; font-size: 3.2em; font-weight: 700;
  color: var(--silk); letter-spacing: 6px;
  text-shadow: 0 0 40px rgba(232,160,69,0.2), 0 4px 8px rgba(0,0,0,0.8);
  animation: title-reveal 1.5s ease-out forwards; opacity: 0; transform: translateY(20px);
}
@keyframes title-reveal { to { opacity: 1; transform: translateY(0); } }
.hero-subtitle {
  font-family: 'Cinzel', serif; font-size: 0.95em; color: var(--bone-dim);
  letter-spacing: 8px; text-transform: uppercase; margin-top: 8px;
  animation: title-reveal 1.5s ease-out 0.3s forwards; opacity: 0; transform: translateY(10px);
}

/* Knight pixel hero */
.knight-hero-wrap {
  position: absolute; right: 5%; top: 0px; opacity: 0;
  animation: hornet-arrive 1s ease-out 0.8s forwards;
  filter: drop-shadow(0 0 20px rgba(184,212,227,0.3));
  transition: transform 0.3s ease;
}
.knight-hero-wrap:hover { transform: rotate(-5deg) scale(1.1); filter: drop-shadow(0 0 30px rgba(184,212,227,0.5)); }
@keyframes hornet-arrive {
  0% { opacity: 0; transform: translateX(60px) translateY(-20px); }
  60% { opacity: 1; transform: translateX(-5px) translateY(2px); }
  100% { opacity: 1; transform: translateX(0) translateY(0); }
}

.pixel-char { image-rendering: pixelated; image-rendering: crisp-edges; }

.needle-divider {
  width: 100%; height: 30px; display: flex; align-items: center; justify-content: center;
  margin: 10px 0 25px; animation: title-reveal 1s ease-out 0.6s forwards; opacity: 0;
}
.needle-line { flex: 1; height: 1px; background: linear-gradient(90deg, transparent, var(--silk-thread), transparent); opacity: 0.4; }
.needle-icon-wrap { width: 40px; flex-shrink: 0; filter: drop-shadow(0 0 6px rgba(232,160,69,0.4)); animation: needle-spin 4s ease-in-out infinite; }
@keyframes needle-spin { 0%, 100% { transform: rotate(0deg); } 25% { transform: rotate(5deg); } 75% { transform: rotate(-5deg); } }

/* Grid */
.main-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.main-grid .full-width { grid-column: 1 / -1; }

/* Panels */
.panel {
  background: var(--panel-bg); border: 1px solid var(--panel-border); border-radius: 10px;
  padding: 24px; position: relative; overflow: hidden; backdrop-filter: blur(8px);
  animation: panel-rise 0.8s ease-out forwards; opacity: 0; transform: translateY(30px);
}
.panel:nth-child(1) { animation-delay: 0.7s; }
.panel:nth-child(2) { animation-delay: 0.9s; }
.panel:nth-child(3) { animation-delay: 1.1s; }
.panel:nth-child(4) { animation-delay: 1.3s; }
@keyframes panel-rise { to { opacity: 1; transform: translateY(0); } }
.panel::before {
  content: ''; position: absolute; top: -1px; left: 20%; right: 20%; height: 1px;
  background: linear-gradient(90deg, transparent, var(--silk-thread), transparent); opacity: 0.6;
}
.panel:hover { border-color: rgba(232,160,69,0.25); box-shadow: 0 0 40px rgba(232,160,69,0.05); }

.panel-header { display: flex; align-items: center; gap: 12px; margin-bottom: 18px; position: relative; z-index: 2; }
.panel-icon { width: 28px; height: 28px; image-rendering: pixelated; filter: drop-shadow(0 0 4px rgba(232,160,69,0.3)); }
.panel-title { font-family: 'Cinzel', serif; font-size: 1.15em; color: var(--silk-thread); letter-spacing: 2px; }

/* Face */
.face-area { text-align: center; position: relative; z-index: 2; }
.face-frame { position: relative; display: inline-block; padding: 12px; }
.face-frame::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0;
  border: 1px solid rgba(184,212,227,0.15); border-radius: 12px; animation: soul-pulse 3s ease-in-out infinite;
}
@keyframes soul-pulse { 0%, 100% { filter: drop-shadow(0 0 12px var(--soul-glow)); } 50% { filter: drop-shadow(0 0 24px rgba(184,212,227,0.6)); } }
.face-img {
  max-width: 100%; height: auto; border-radius: 8px;
  filter: invert(1) sepia(0.15) saturate(1.2) hue-rotate(10deg) brightness(0.85) contrast(1.1);
  background: rgba(10,10,20,0.8); image-rendering: pixelated; transition: filter 0.5s;
}

.grub-wrap {
  position: absolute; bottom: -10px; right: -30px; width: 56px;
  animation: grub-wiggle 2s ease-in-out infinite;
  filter: drop-shadow(0 0 8px rgba(160,210,100,0.3));
  cursor: pointer; z-index: 5;
}
.grub-wrap:hover { animation: grub-happy 0.3s ease-in-out infinite; }
@keyframes grub-wiggle { 0%, 100% { transform: rotate(-3deg) translateY(0); } 50% { transform: rotate(3deg) translateY(-3px); } }
@keyframes grub-happy { 0%, 100% { transform: scale(1) rotate(0); } 25% { transform: scale(1.15) rotate(-8deg); } 75% { transform: scale(1.15) rotate(8deg); } }

/* Geo Stats */
.geo-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; position: relative; z-index: 2; }
.geo-item {
  background: rgba(20,22,40,0.6); border: 1px solid rgba(212,170,64,0.1); border-radius: 8px;
  padding: 16px; text-align: center; transition: all 0.3s ease;
}
.geo-item:hover { border-color: rgba(212,170,64,0.3); transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.3); }
.geo-value { font-family: 'Cinzel Decorative', serif; font-size: 2em; color: var(--geo); text-shadow: 0 0 15px rgba(212,170,64,0.3); line-height: 1.1; }
.geo-label { font-family: 'Cinzel', serif; font-size: 0.7em; color: var(--bone-dim); text-transform: uppercase; letter-spacing: 3px; margin-top: 6px; }

/* Secrets */
.secrets-area { position: relative; z-index: 2; }
.cracked-item {
  display: flex; justify-content: space-between; align-items: center;
  padding: 14px 18px; margin-bottom: 10px;
  background: linear-gradient(135deg, rgba(201,74,63,0.1), rgba(232,93,58,0.05));
  border: 1px solid rgba(201,74,63,0.2); border-left: 3px solid var(--hornet-red);
  border-radius: 6px; transition: all 0.3s ease;
  opacity: 1;
}
.cracked-item:hover { background: linear-gradient(135deg, rgba(201,74,63,0.18), rgba(232,93,58,0.1)); transform: translateX(4px); }
.cracked-ssid { font-family: 'Cinzel', serif; color: var(--silk); font-size: 1.05em; }
.cracked-pass {
  font-family: 'Cormorant Garamond', serif; font-weight: 600; font-size: 1.1em;
  color: var(--hornet-bright); background: rgba(232,93,58,0.1); padding: 5px 14px;
  border-radius: 4px; cursor: pointer; transition: all 0.2s;
}
.cracked-pass:hover { background: rgba(232,93,58,0.25); color: #ff8a65; }
.cracked-pass.copied { background: rgba(160,210,100,0.15) !important; color: #a0d264 !important; }

.no-secrets { text-align: center; padding: 40px 20px; color: var(--bone-dim); font-style: italic; font-size: 1.1em; }
.no-secrets .elderbug-pixel { width: 64px; margin-bottom: 15px; image-rendering: pixelated; opacity: 0.6; animation: elderbug-idle 4s ease-in-out infinite; }
@keyframes elderbug-idle { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }

/* Table */
.threads-table { width: 100%; border-collapse: separate; border-spacing: 0 4px; position: relative; z-index: 2; }
.threads-table th {
  font-family: 'Cinzel', serif; font-size: 0.72em; color: var(--silk-thread);
  text-align: left; padding: 10px 14px; letter-spacing: 2px; text-transform: uppercase;
  border-bottom: 1px solid rgba(232,160,69,0.15);
}
.threads-table td { padding: 12px 14px; font-size: 0.95em; background: rgba(20,22,40,0.4); transition: background 0.3s; }
.threads-table tr:hover td { background: rgba(232,160,69,0.06); }
.threads-table tr td:first-child { border-radius: 6px 0 0 6px; }
.threads-table tr td:last-child { border-radius: 0 6px 6px 0; }
.ssid-name { font-family: 'Cinzel', serif; color: var(--silk); font-weight: 600; }
.bssid-text { color: var(--bone-dim); font-size: 0.88em; }
.badge { display: inline-flex; align-items: center; gap: 5px; padding: 3px 10px; border-radius: 12px; font-family: 'Cinzel', serif; font-size: 0.7em; letter-spacing: 1px; }
.badge-cracked { background: rgba(201,74,63,0.15); color: var(--hornet-bright); border: 1px solid rgba(201,74,63,0.3); }
.badge-pending { background: rgba(184,212,227,0.08); color: var(--soul); border: 1px solid rgba(184,212,227,0.15); }

/* Bench */
.bench-section { text-align: center; padding: 40px 0 30px; animation: panel-rise 0.8s ease-out 1.5s forwards; opacity: 0; }
.bench-pixel { width: 128px; image-rendering: pixelated; opacity: 0.3; margin-bottom: 10px; transition: opacity 0.5s; filter: drop-shadow(0 0 10px rgba(232,160,69,0.1)); }
.bench-section:hover .bench-pixel { opacity: 0.6; filter: drop-shadow(0 0 20px rgba(232,160,69,0.3)); }
.bench-text { font-family: 'Cinzel', serif; font-size: 0.75em; color: var(--bone-dim); letter-spacing: 4px; text-transform: uppercase; }
.live-dot { display: inline-block; width: 6px; height: 6px; background: var(--soul); border-radius: 50%; margin-right: 8px; animation: soul-pulse-dot 2s ease-in-out infinite; }
@keyframes soul-pulse-dot { 0%, 100% { box-shadow: 0 0 0 0 var(--soul-glow); opacity: 1; } 50% { box-shadow: 0 0 0 6px transparent; opacity: 0.6; } }

/* Floating characters */
.floating-char { position: fixed; pointer-events: none; z-index: 5; image-rendering: pixelated; }
.cornifer-wrap { bottom: 8%; left: 3%; width: 72px; opacity: 0; animation: char-fade-in 2s ease-out 2s forwards, cornifer-bob 5s ease-in-out 2s infinite; filter: drop-shadow(0 0 8px rgba(232,160,69,0.2)); }
@keyframes char-fade-in { to { opacity: 0.85; } }
@keyframes cornifer-bob { 0%, 100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-6px) rotate(2deg); } }
.quirrel-wrap { bottom: 15%; right: 3%; width: 72px; opacity: 0; animation: char-fade-in 2s ease-out 3s forwards, quirrel-think 6s ease-in-out 3s infinite; filter: drop-shadow(0 0 8px rgba(74,111,165,0.3)); }
@keyframes quirrel-think { 0%, 100% { transform: translateY(0); } 30% { transform: translateY(-5px); } 60% { transform: translateY(-2px) scaleX(-1); } }

@media (max-width: 850px) {
  .main-grid { grid-template-columns: 1fr; }
  .hero-title { font-size: 2em; }
  .hornet-hero-wrap { width: 80px; right: 2%; top: 50px; }
  .cornifer-wrap, .quirrel-wrap { display: none; }
}
@media (max-width: 500px) {
  .geo-grid { grid-template-columns: 1fr 1fr; }
  .hero-title { font-size: 1.5em; letter-spacing: 2px; }
}
</style>
</head>
<body>

<!-- Loading -->
<div class="loading-screen" id="loadingScreen">
  <!-- The Knight pixel art 16x16 -->
  <svg class="pixel-knight-load pixel-char" viewBox="0 0 16 16" width="80" height="80" shape-rendering="crispEdges">
    <rect x="6" y="0" width="1" height="3" fill="#e8dcc8"/>
    <rect x="9" y="0" width="1" height="3" fill="#e8dcc8"/>
    <rect x="5" y="3" width="2" height="1" fill="#1a1a2e"/>
    <rect x="9" y="3" width="2" height="1" fill="#1a1a2e"/>
    <rect x="4" y="4" width="8" height="1" fill="#1a1a2e"/>
    <rect x="3" y="5" width="10" height="1" fill="#d4c8b0"/>
    <rect x="3" y="6" width="2" height="1" fill="#d4c8b0"/><rect x="6" y="6" width="4" height="1" fill="#d4c8b0"/><rect x="11" y="6" width="2" height="1" fill="#d4c8b0"/>
    <rect x="3" y="7" width="10" height="1" fill="#d4c8b0"/>
    <rect x="4" y="8" width="8" height="1" fill="#d4c8b0"/>
    <rect x="5" y="9" width="6" height="1" fill="#1a1a2e"/>
    <rect x="5" y="10" width="6" height="1" fill="#3a3848"/>
    <rect x="4" y="11" width="8" height="1" fill="#3a3848"/>
    <rect x="4" y="12" width="8" height="1" fill="#3a3848"/>
    <rect x="5" y="13" width="2" height="1" fill="#3a3848"/><rect x="9" y="13" width="2" height="1" fill="#3a3848"/>
    <rect x="4" y="14" width="2" height="1" fill="#2a2838"/><rect x="10" y="14" width="2" height="1" fill="#2a2838"/>
    <rect x="4" y="15" width="2" height="1" fill="#1a1a2e"/><rect x="10" y="15" width="2" height="1" fill="#1a1a2e"/>
  </svg>
  <div class="loading-text">Entering Hallownest...</div>
</div>

<div class="bg-layer bg-cavern"></div>
<div class="bg-layer bg-threads"></div>
<div class="bg-layer bg-vignette"></div>
<canvas id="particles"></canvas>

<!-- Cornifer pixel art -->
<div class="floating-char cornifer-wrap">
  <svg class="pixel-char" viewBox="0 0 16 18" width="72" height="81" shape-rendering="crispEdges">
    <rect x="3" y="0" width="1" height="1" fill="#5a5040"/><rect x="12" y="0" width="1" height="1" fill="#5a5040"/>
    <rect x="4" y="1" width="1" height="1" fill="#5a5040"/><rect x="11" y="1" width="1" height="1" fill="#5a5040"/>
    <rect x="4" y="2" width="1" height="1" fill="#5a5040"/><rect x="11" y="2" width="1" height="1" fill="#5a5040"/>
    <rect x="5" y="3" width="6" height="1" fill="#4a4238"/>
    <rect x="4" y="4" width="8" height="1" fill="#4a4238"/>
    <rect x="4" y="5" width="2" height="1" fill="#4a4238"/><rect x="7" y="5" width="2" height="1" fill="#4a4238"/><rect x="10" y="5" width="2" height="1" fill="#4a4238"/>
    <rect x="6" y="5" width="1" height="1" fill="#1a1a14"/><rect x="9" y="5" width="1" height="1" fill="#1a1a14"/>
    <rect x="4" y="6" width="8" height="1" fill="#4a4238"/>
    <rect x="5" y="7" width="6" height="1" fill="#3a3530"/>
    <rect x="4" y="8" width="8" height="2" fill="#3a3530"/>
    <rect x="4" y="10" width="8" height="2" fill="#3a3530"/>
    <rect x="5" y="12" width="6" height="1" fill="#3a3530"/>
    <rect x="5" y="13" width="2" height="1" fill="#2a2520"/><rect x="9" y="13" width="2" height="1" fill="#2a2520"/>
    <!-- Paper/map -->
    <rect x="0" y="9" width="4" height="5" fill="#e8dcc8"/>
    <rect x="1" y="10" width="2" height="1" fill="#8a7f6e"/>
    <rect x="1" y="12" width="2" height="1" fill="#8a7f6e"/>
  </svg>
</div>

<!-- Quirrel pixel art -->
<div class="floating-char quirrel-wrap">
  <svg class="pixel-char" viewBox="0 0 16 18" width="72" height="81" shape-rendering="crispEdges">
    <rect x="4" y="0" width="8" height="1" fill="#5a7898"/>
    <rect x="3" y="1" width="10" height="1" fill="#5a7898"/>
    <rect x="3" y="2" width="10" height="1" fill="#4a6080"/>
    <rect x="4" y="3" width="8" height="1" fill="#3a4858"/>
    <rect x="3" y="4" width="10" height="1" fill="#3a4858"/>
    <rect x="3" y="5" width="2" height="1" fill="#3a4858"/><rect x="6" y="5" width="4" height="1" fill="#3a4858"/><rect x="11" y="5" width="2" height="1" fill="#3a4858"/>
    <rect x="5" y="5" width="1" height="1" fill="#b8d4e3"/><rect x="10" y="5" width="1" height="1" fill="#b8d4e3"/>
    <rect x="3" y="6" width="10" height="1" fill="#3a4858"/>
    <rect x="4" y="7" width="8" height="1" fill="#2a3848"/>
    <rect x="4" y="8" width="8" height="2" fill="#2a3848"/>
    <rect x="4" y="10" width="8" height="2" fill="#2a3848"/>
    <rect x="5" y="12" width="6" height="1" fill="#2a3848"/>
    <rect x="5" y="13" width="2" height="1" fill="#1a2838"/><rect x="9" y="13" width="2" height="1" fill="#1a2838"/>
    <!-- Nail -->
    <rect x="14" y="1" width="1" height="13" fill="#8a9aaa"/>
    <rect x="13" y="0" width="1" height="1" fill="#a0b0c0"/><rect x="15" y="0" width="1" height="1" fill="#a0b0c0"/>
    <rect x="14" y="0" width="1" height="1" fill="#c0c8d0"/>
  </svg>
</div>

<div class="container">
  <div class="hero">
    <h1 class="hero-title">SilkDash</h1>
    <div class="hero-subtitle">Pwnagotchi &middot; Hallownest Network</div>

    <!-- The Knight pixel art - dynamic pose based on tinbeanie's pixel art -->
    <div class="knight-hero-wrap">
      <svg class="pixel-char" viewBox="0 0 28 30" width="140" height="150" shape-rendering="crispEdges">
        <!-- Left horn - curves up and outward -->
        <rect x="1" y="0" width="1" height="1" fill="#1a1a2e"/>
        <rect x="2" y="0" width="2" height="1" fill="#e0dcd4"/>
        <rect x="1" y="1" width="1" height="1" fill="#e0dcd4"/>
        <rect x="2" y="1" width="1" height="1" fill="#d8d0c8"/>
        <rect x="3" y="1" width="1" height="1" fill="#1a1a2e"/>
        <rect x="2" y="2" width="1" height="1" fill="#1a1a2e"/>
        <rect x="3" y="2" width="2" height="1" fill="#e0dcd4"/>
        <rect x="5" y="2" width="1" height="1" fill="#1a1a2e"/>
        <rect x="4" y="3" width="1" height="1" fill="#1a1a2e"/>
        <rect x="5" y="3" width="2" height="1" fill="#e0dcd4"/>
        <rect x="7" y="3" width="1" height="1" fill="#1a1a2e"/>
        <rect x="6" y="4" width="1" height="1" fill="#1a1a2e"/>
        <rect x="7" y="4" width="2" height="1" fill="#e0dcd4"/>
        <rect x="9" y="4" width="1" height="1" fill="#1a1a2e"/>
        <rect x="8" y="5" width="1" height="1" fill="#1a1a2e"/>
        <rect x="9" y="5" width="2" height="1" fill="#e0dcd4"/>
        <!-- Right horn - mirrored -->
        <rect x="26" y="0" width="1" height="1" fill="#1a1a2e"/>
        <rect x="24" y="0" width="2" height="1" fill="#e0dcd4"/>
        <rect x="26" y="1" width="1" height="1" fill="#e0dcd4"/>
        <rect x="25" y="1" width="1" height="1" fill="#d8d0c8"/>
        <rect x="24" y="1" width="1" height="1" fill="#1a1a2e"/>
        <rect x="25" y="2" width="1" height="1" fill="#1a1a2e"/>
        <rect x="22" y="2" width="1" height="1" fill="#1a1a2e"/>
        <rect x="23" y="2" width="2" height="1" fill="#e0dcd4"/>
        <rect x="23" y="3" width="1" height="1" fill="#1a1a2e"/>
        <rect x="21" y="3" width="2" height="1" fill="#e0dcd4"/>
        <rect x="20" y="3" width="1" height="1" fill="#1a1a2e"/>
        <rect x="21" y="4" width="1" height="1" fill="#1a1a2e"/>
        <rect x="18" y="4" width="1" height="1" fill="#1a1a2e"/>
        <rect x="19" y="4" width="2" height="1" fill="#e0dcd4"/>
        <rect x="19" y="5" width="1" height="1" fill="#1a1a2e"/>
        <rect x="17" y="5" width="2" height="1" fill="#e0dcd4"/>
        <!-- Head - white mask -->
        <rect x="10" y="5" width="1" height="1" fill="#1a1a2e"/>
        <rect x="11" y="5" width="6" height="1" fill="#e0dcd4"/>
        <rect x="17" y="5" width="0" height="0" fill="none"/>
        <rect x="9" y="6" width="1" height="1" fill="#1a1a2e"/>
        <rect x="10" y="6" width="8" height="1" fill="#e0dcd4"/>
        <rect x="18" y="6" width="1" height="1" fill="#1a1a2e"/>
        <rect x="9" y="7" width="1" height="1" fill="#1a1a2e"/>
        <rect x="10" y="7" width="8" height="1" fill="#e0dcd4"/>
        <rect x="18" y="7" width="1" height="1" fill="#1a1a2e"/>
        <!-- Eyes -->
        <rect x="9" y="8" width="1" height="1" fill="#1a1a2e"/>
        <rect x="10" y="8" width="1" height="1" fill="#e0dcd4"/>
        <rect x="11" y="8" width="2" height="2" fill="#1a1a2e"/>
        <rect x="13" y="8" width="2" height="1" fill="#e0dcd4"/>
        <rect x="15" y="8" width="2" height="2" fill="#1a1a2e"/>
        <rect x="17" y="8" width="1" height="1" fill="#e0dcd4"/>
        <rect x="18" y="8" width="1" height="1" fill="#1a1a2e"/>
        <!-- Below eyes -->
        <rect x="9" y="9" width="1" height="1" fill="#1a1a2e"/>
        <rect x="10" y="9" width="1" height="1" fill="#e0dcd4"/>
        <rect x="13" y="9" width="2" height="1" fill="#e0dcd4"/>
        <rect x="17" y="9" width="1" height="1" fill="#e0dcd4"/>
        <rect x="18" y="9" width="1" height="1" fill="#1a1a2e"/>
        <rect x="10" y="10" width="1" height="1" fill="#1a1a2e"/>
        <rect x="11" y="10" width="6" height="1" fill="#e0dcd4"/>
        <rect x="17" y="10" width="1" height="1" fill="#1a1a2e"/>
        <!-- Lower face -->
        <rect x="11" y="11" width="1" height="1" fill="#1a1a2e"/>
        <rect x="12" y="11" width="4" height="1" fill="#e0dcd4"/>
        <rect x="16" y="11" width="1" height="1" fill="#1a1a2e"/>
        <rect x="12" y="12" width="1" height="1" fill="#1a1a2e"/>
        <rect x="13" y="12" width="2" height="1" fill="#e0dcd4"/>
        <rect x="15" y="12" width="1" height="1" fill="#1a1a2e"/>
        <!-- Cloak - flowing dynamic -->
        <rect x="12" y="13" width="4" height="1" fill="#1a1a2e"/>
        <rect x="8" y="14" width="12" height="1" fill="#1a1a2e"/>
        <rect x="5" y="15" width="18" height="1" fill="#1a1a2e"/>
        <rect x="4" y="16" width="20" height="1" fill="#1a1a2e"/>
        <rect x="3" y="17" width="22" height="1" fill="#1a1a2e"/>
        <rect x="3" y="18" width="22" height="1" fill="#2a2a3e"/>
        <rect x="4" y="19" width="20" height="1" fill="#2a2a3e"/>
        <rect x="6" y="20" width="16" height="1" fill="#1a1a2e"/>
        <!-- Cloak highlights (edges lighter) -->
        <rect x="5" y="16" width="2" height="1" fill="#3a3a50"/>
        <rect x="21" y="16" width="2" height="1" fill="#3a3a50"/>
        <rect x="3" y="17" width="3" height="1" fill="#3a3a50"/>
        <rect x="22" y="17" width="3" height="1" fill="#3a3a50"/>
        <rect x="3" y="18" width="2" height="1" fill="#3a3a50"/>
        <rect x="23" y="18" width="2" height="1" fill="#3a3a50"/>
        <!-- Body -->
        <rect x="10" y="21" width="8" height="1" fill="#1a1a2e"/>
        <!-- Legs - dynamic pose -->
        <rect x="10" y="22" width="3" height="1" fill="#1a1a2e"/>
        <rect x="15" y="22" width="3" height="1" fill="#1a1a2e"/>
        <rect x="9" y="23" width="3" height="1" fill="#1a1a2e"/>
        <rect x="16" y="23" width="2" height="1" fill="#1a1a2e"/>
        <rect x="8" y="24" width="2" height="1" fill="#1a1a2e"/>
        <rect x="17" y="24" width="2" height="1" fill="#1a1a2e"/>
        <rect x="8" y="25" width="1" height="1" fill="#1a1a2e"/>
        <rect x="18" y="25" width="1" height="1" fill="#1a1a2e"/>
        <!-- Nail (sword) held to the right -->
        <rect x="24" y="12" width="1" height="1" fill="#c0c0d0"/>
        <rect x="23" y="13" width="2" height="1" fill="#a0a0b0"/>
        <rect x="22" y="14" width="2" height="1" fill="#a0a0b0"/>
        <rect x="21" y="15" width="2" height="1" fill="#8a8a9a"/>
        <rect x="20" y="16" width="2" height="1" fill="#8a8a9a"/>
        <rect x="20" y="17" width="1" height="1" fill="#707080"/>
      </svg>
    </div>
  </div>

  <div class="needle-divider">
    <div class="needle-line"></div>
    <div class="needle-icon-wrap">
      <svg class="pixel-char" viewBox="0 0 12 12" width="40" height="40" shape-rendering="crispEdges">
        <rect x="9" y="1" width="1" height="1" fill="#e8a045"/>
        <rect x="10" y="0" width="1" height="1" fill="#e8a045"/>
        <rect x="8" y="2" width="1" height="1" fill="#e8a045"/>
        <rect x="7" y="3" width="1" height="1" fill="#e8a045"/>
        <rect x="6" y="4" width="1" height="1" fill="#e8a045"/>
        <rect x="5" y="5" width="1" height="1" fill="#e8a045"/>
        <rect x="4" y="6" width="1" height="1" fill="#e8a045"/>
        <rect x="3" y="7" width="1" height="1" fill="#e8a045"/>
        <rect x="2" y="8" width="1" height="1" fill="#c94a3f"/>
        <rect x="1" y="9" width="2" height="1" fill="#c94a3f"/>
        <rect x="0" y="10" width="1" height="1" fill="#c94a3f"/>
      </svg>
    </div>
    <div class="needle-line"></div>
  </div>

  <div class="main-grid">
    <!-- Face Panel -->
    <div class="panel">
      <div class="panel-header">
        <!-- Small Knight mask pixel icon -->
        <svg class="panel-icon pixel-char" viewBox="0 0 10 10" width="28" height="28" shape-rendering="crispEdges">
          <rect x="3" y="0" width="4" height="1" fill="#e8a045"/>
          <rect x="2" y="1" width="6" height="1" fill="#e8a045"/>
          <rect x="1" y="2" width="8" height="1" fill="#d4c8b0"/>
          <rect x="1" y="3" width="2" height="1" fill="#d4c8b0"/><rect x="4" y="3" width="2" height="1" fill="#d4c8b0"/><rect x="7" y="3" width="2" height="1" fill="#d4c8b0"/>
          <rect x="3" y="3" width="1" height="1" fill="#0a0b16"/><rect x="6" y="3" width="1" height="1" fill="#0a0b16"/>
          <rect x="1" y="4" width="8" height="1" fill="#d4c8b0"/>
          <rect x="2" y="5" width="6" height="1" fill="#d4c8b0"/>
        </svg>
        <span class="panel-title">The Vessel</span>
      </div>
      <div class="face-area">
        <div class="face-frame">
          <img src="/ui" class="face-img" id="faceImg" alt="pwnagotchi face">
          <!-- Grub pixel art -->
          <div class="grub-wrap" id="grubSvg">
            <svg class="pixel-char" viewBox="0 0 12 14" width="56" height="65" shape-rendering="crispEdges">
              <!-- Jar lid -->
              <rect x="2" y="0" width="8" height="1" fill="#6a8aaa"/>
              <rect x="1" y="1" width="10" height="1" fill="#5a7a9a"/>
              <!-- Jar sides -->
              <rect x="1" y="2" width="1" height="9" fill="#3a5a7a"/><rect x="10" y="2" width="1" height="9" fill="#3a5a7a"/>
              <rect x="1" y="11" width="10" height="1" fill="#3a5a7a"/>
              <!-- Jar glass fill -->
              <rect x="2" y="2" width="8" height="9" fill="rgba(184,212,227,0.08)"/>
              <!-- Grub head -->
              <rect x="4" y="4" width="4" height="2" fill="#b8e870"/>
              <!-- Grub eyes -->
              <rect x="4" y="4" width="1" height="1" fill="#2a3a18"/><rect x="7" y="4" width="1" height="1" fill="#2a3a18"/>
              <!-- Grub body -->
              <rect x="3" y="6" width="6" height="3" fill="#a0d264"/>
              <rect x="4" y="9" width="4" height="1" fill="#90c254"/>
              <!-- Grub mouth -->
              <rect x="5" y="5" width="2" height="1" fill="#7ab844"/>
            </svg>
          </div>
        </div>
      </div>
    </div>

    <!-- Stats Panel -->
    <div class="panel">
      <div class="panel-header">
        <!-- Geo coin pixel icon -->
        <svg class="panel-icon pixel-char" viewBox="0 0 10 10" width="28" height="28" shape-rendering="crispEdges">
          <rect x="3" y="1" width="4" height="1" fill="#d4aa40"/>
          <rect x="2" y="2" width="6" height="1" fill="#d4aa40"/>
          <rect x="1" y="3" width="8" height="4" fill="#d4aa40"/>
          <rect x="4" y="4" width="2" height="2" fill="#f0c760"/>
          <rect x="2" y="7" width="6" height="1" fill="#d4aa40"/>
          <rect x="3" y="8" width="4" height="1" fill="#d4aa40"/>
        </svg>
        <span class="panel-title">Hunt Tally</span>
      </div>
      <div class="geo-grid">
        <div class="geo-item"><div class="geo-value" id="totalHs">--</div><div class="geo-label">Handshakes</div></div>
        <div class="geo-item"><div class="geo-value" id="totalCracked">--</div><div class="geo-label">Cracked</div></div>
        <div class="geo-item"><div class="geo-value" id="totalNets">--</div><div class="geo-label">Networks</div></div>
        <div class="geo-item"><div class="geo-value" id="successRate">--</div><div class="geo-label">Success</div></div>
      </div>
    </div>

    <!-- Silk Secrets -->
    <div class="panel full-width">
      <div class="panel-header">
        <!-- Key pixel icon -->
        <svg class="panel-icon pixel-char" viewBox="0 0 10 10" width="28" height="28" shape-rendering="crispEdges">
          <rect x="3" y="0" width="4" height="1" fill="#c94a3f"/>
          <rect x="2" y="1" width="6" height="1" fill="#c94a3f"/>
          <rect x="2" y="2" width="1" height="1" fill="#c94a3f"/><rect x="7" y="2" width="1" height="1" fill="#c94a3f"/>
          <rect x="2" y="3" width="6" height="1" fill="#c94a3f"/>
          <rect x="4" y="4" width="2" height="1" fill="#c94a3f"/>
          <rect x="4" y="5" width="2" height="1" fill="#c94a3f"/>
          <rect x="4" y="6" width="4" height="1" fill="#c94a3f"/>
          <rect x="4" y="7" width="2" height="1" fill="#c94a3f"/>
          <rect x="4" y="8" width="4" height="1" fill="#c94a3f"/>
        </svg>
        <span class="panel-title">Silk Secrets</span>
        <span class="live-dot" style="margin-left:8px;"></span>
      </div>
      <div class="secrets-area" id="crackedList"></div>
    </div>

    <!-- Captured Threads -->
    <div class="panel full-width">
      <div class="panel-header">
        <svg class="panel-icon pixel-char" viewBox="0 0 10 10" width="28" height="28" shape-rendering="crispEdges">
          <rect x="1" y="2" width="1" height="1" fill="#e8a045"/>
          <rect x="2" y="3" width="1" height="1" fill="#e8a045"/>
          <rect x="3" y="4" width="1" height="1" fill="#e8a045"/>
          <rect x="4" y="5" width="1" height="1" fill="#e8a045"/>
          <rect x="5" y="4" width="1" height="1" fill="#e8a045"/>
          <rect x="6" y="3" width="1" height="1" fill="#e8a045"/>
          <rect x="7" y="4" width="1" height="1" fill="#e8a045"/>
          <rect x="8" y="5" width="1" height="1" fill="#e8a045"/>
        </svg>
        <span class="panel-title">Captured Threads</span>
      </div>
      <table class="threads-table">
        <thead><tr><th>SSID</th><th>BSSID</th><th>Size</th><th>Captured</th><th>Status</th></tr></thead>
        <tbody id="hsTableBody"></tbody>
      </table>
    </div>
  </div>

  <!-- Bench footer -->
  <div class="bench-section">
    <svg class="bench-pixel pixel-char" viewBox="0 0 24 12" width="128" height="64" shape-rendering="crispEdges">
      <rect x="3" y="0" width="1" height="4" fill="#5a5040"/><rect x="20" y="0" width="1" height="4" fill="#5a5040"/>
      <rect x="3" y="1" width="18" height="1" fill="#5a5040"/>
      <rect x="2" y="4" width="20" height="2" fill="#4a4238"/>
      <rect x="4" y="6" width="1" height="5" fill="#3a3530"/><rect x="19" y="6" width="1" height="5" fill="#3a3530"/>
      <rect x="3" y="11" width="3" height="1" fill="#2a2520"/><rect x="18" y="11" width="3" height="1" fill="#2a2520"/>
      <!-- Lantern glow -->
      <rect x="11" y="0" width="2" height="1" fill="rgba(232,160,69,0.3)"/>
    </svg>
    <div class="bench-text"><span class="live-dot"></span>Auto-refresh 15s &middot; Rest here, weary hunter</div>
  </div>
</div>

<script>
/* Particles */
!function(){var c=document.getElementById("particles"),x=c.getContext("2d"),ps=[],W,H;function r(){W=c.width=innerWidth;H=c.height=innerHeight}r();addEventListener("resize",r);var co=["184,212,227","232,160,69","212,200,176","201,74,63"];for(var i=0;i<50;i++)ps.push({x:Math.random()*W,y:Math.random()*H,s:Math.random()*2.5+.5,vy:-(Math.random()*.3+.1),vx:(Math.random()-.5)*.2,o:Math.random()*.5+.1,p:Math.random()*6.28,ps:Math.random()*.02+.005,c:co[Math.floor(Math.random()*co.length)]});!function d(){x.clearRect(0,0,W,H);ps.forEach(function(p){p.x+=p.vx;p.y+=p.vy;p.p+=p.ps;var a=p.o*(.5+.5*Math.sin(p.p));if(p.y<-10){p.y=H+10;p.x=Math.random()*W}if(p.x<-10)p.x=W+10;if(p.x>W+10)p.x=-10;x.beginPath();x.arc(p.x,p.y,p.s,0,6.28);x.fillStyle="rgba("+p.c+","+a+")";x.fill();x.beginPath();x.arc(p.x,p.y,p.s*3,0,6.28);x.fillStyle="rgba("+p.c+","+(a*.15)+")";x.fill()});requestAnimationFrame(d)}()}();

/* Loading */
addEventListener("load",function(){setTimeout(function(){document.getElementById("loadingScreen").classList.add("hidden")},1200)});

/* Grub click */
document.getElementById("grubSvg").addEventListener("click",function(e){
  e.stopPropagation();
  this.style.animation="grub-happy 0.3s ease-in-out 3";
  var s=this;setTimeout(function(){s.style.animation="grub-wiggle 2s ease-in-out infinite"},900);
});

/* Copy password */
document.addEventListener("click",function(e){
  if(e.target.classList.contains("cracked-pass")){
    var t=e.target.textContent;
    if(navigator.clipboard)navigator.clipboard.writeText(t);
    else{var a=document.createElement("textarea");a.value=t;document.body.appendChild(a);a.select();document.execCommand("copy");document.body.removeChild(a)}
    e.target.classList.add("copied");setTimeout(function(){e.target.classList.remove("copied")},2000);
  }
});

/* Data */
function refreshFace(){document.getElementById("faceImg").src="/ui?"+Date.now()}

function norm(s){return s.replace(/[^a-zA-Z0-9]/g,"").toLowerCase()}
function normB(s){return s.replace(/:/g,"").toLowerCase()}

function fetchData(){
  fetch("/plugins/silkdash/api/data",{credentials:"same-origin"})
  .then(function(r){return r.json()})
  .then(function(d){
    document.getElementById("totalHs").textContent=d.total_handshakes;
    document.getElementById("totalCracked").textContent=d.total_cracked;
    document.getElementById("totalNets").textContent=d.total_handshakes;
    document.getElementById("successRate").textContent=d.total_handshakes>0?Math.round(d.total_cracked/d.total_handshakes*100)+"%":"0%";

    /* Cracked list */
    var cl=document.getElementById("crackedList");
    while(cl.firstChild)cl.removeChild(cl.firstChild);
    if(d.cracked.length===0){
      var ns=document.createElement("div");ns.className="no-secrets";
      var eb='<svg class="elderbug-pixel pixel-char" viewBox="0 0 12 16" width="64" height="85" shape-rendering="crispEdges">';
      eb+='<rect x="4" y="0" width="4" height="1" fill="#5a5040"/>';
      eb+='<rect x="3" y="1" width="6" height="1" fill="#5a5040"/>';
      eb+='<rect x="3" y="2" width="2" height="1" fill="#5a5040"/><rect x="7" y="2" width="2" height="1" fill="#5a5040"/>';
      eb+='<rect x="5" y="2" width="1" height="1" fill="#1a1a14"/><rect x="6" y="2" width="1" height="1" fill="#1a1a14"/>';
      eb+='<rect x="3" y="3" width="6" height="1" fill="#4a4238"/>';
      eb+='<rect x="4" y="4" width="4" height="1" fill="#4a4238"/>';
      eb+='<rect x="3" y="5" width="6" height="4" fill="#3a3530"/>';
      eb+='<rect x="3" y="9" width="6" height="2" fill="#3a3530"/>';
      eb+='<rect x="3" y="11" width="2" height="2" fill="#2a2520"/><rect x="7" y="11" width="2" height="2" fill="#2a2520"/>';
      eb+='<rect x="9" y="6" width="1" height="5" fill="#5a5040"/>';
      eb+='</svg>';
      ns.insertAdjacentHTML("beforeend",eb);
      var txt=document.createElement("div");txt.textContent="The silk has not yet revealed any secrets...";
      var sub=document.createElement("div");sub.textContent="Elderbug waits patiently at the well";sub.style.cssText="font-size:0.8em;margin-top:5px;color:#5a5040";
      ns.appendChild(txt);ns.appendChild(sub);cl.appendChild(ns);
    } else {
      d.cracked.forEach(function(c){
        var row=document.createElement("div");row.className="cracked-item";
        var s=document.createElement("span");s.className="cracked-ssid";s.textContent=c.ssid;
        var p=document.createElement("span");p.className="cracked-pass";p.textContent=c.password;
        row.appendChild(s);row.appendChild(p);cl.appendChild(row);
      });
    }

    /* Table */
    var tb=document.getElementById("hsTableBody");
    while(tb.firstChild)tb.removeChild(tb.firstChild);
    if(d.handshakes.length===0){
      var er=document.createElement("tr");var et=document.createElement("td");
      et.colSpan=5;et.style.cssText="text-align:center;color:var(--bone-dim);padding:30px;font-style:italic";
      et.textContent="No threads captured yet...";er.appendChild(et);tb.appendChild(er);
    } else {
      d.handshakes.forEach(function(h){
        var matched=d.cracked.some(function(c){return norm(c.ssid)===norm(h.ssid)||normB(c.bssid)===normB(h.bssid)});
        var tr=document.createElement("tr");
        var t1=document.createElement("td");t1.className="ssid-name";t1.textContent=h.ssid;
        var t2=document.createElement("td");t2.className="bssid-text";t2.textContent=h.bssid;
        var t3=document.createElement("td");t3.style.color="var(--soul)";t3.textContent=h.size;
        var t4=document.createElement("td");t4.style.cssText="color:var(--bone-dim);font-size:0.88em";t4.textContent=h.date;
        var t5=document.createElement("td");
        var b=document.createElement("span");
        b.className=matched?"badge badge-cracked":"badge badge-pending";
        b.textContent=matched?"\u2716 CRACKED":"\u25CB PENDING";
        t5.appendChild(b);
        tr.appendChild(t1);tr.appendChild(t2);tr.appendChild(t3);tr.appendChild(t4);tr.appendChild(t5);
        tb.appendChild(tr);
      });
    }
  })
  .catch(function(e){console.error("SilkDash:",e)});
}

fetchData();refreshFace();
setInterval(fetchData,15000);
setInterval(refreshFace,5000);
</script>
</body>
</html>
'''


class SilkDash(plugins.Plugin):
    __author__ = 'JovY'
    __version__ = '3.0.0'
    __license__ = 'GPL3'
    __description__ = 'Hollow Knight Silksong themed dashboard for Pwnagotchi'

    def __init__(self):
        self.ready = False

    def on_loaded(self):
        logging.info("SilkDash: plugin loaded")
        self.ready = True

    def _get_handshakes(self):
        handshakes = []
        pcap_files = glob.glob(os.path.join(HANDSHAKE_DIR, '*.pcap'))
        for f in sorted(pcap_files, key=os.path.getmtime, reverse=True):
            basename = os.path.basename(f)
            name = basename.replace('.pcap', '')
            parts = name.rsplit('_', 1)
            ssid = parts[0] if len(parts) == 2 else name
            bssid_raw = parts[1] if len(parts) == 2 else ''
            bssid = ':'.join(bssid_raw[i:i+2] for i in range(0, len(bssid_raw), 2)) if bssid_raw else '??'
            size_bytes = os.path.getsize(f)
            if size_bytes > 1024 * 1024:
                size_str = f"{size_bytes / (1024*1024):.1f} MB"
            elif size_bytes > 1024:
                size_str = f"{size_bytes / 1024:.1f} KB"
            else:
                size_str = f"{size_bytes} B"
            from datetime import datetime
            mtime = datetime.fromtimestamp(os.path.getmtime(f))
            date_str = mtime.strftime('%Y-%m-%d %H:%M')
            handshakes.append({
                'ssid': ssid, 'bssid': bssid.upper(),
                'size': size_str, 'date': date_str, 'file': basename
            })
        return handshakes

    def _get_cracked(self):
        cracked = []
        cracked_ssids = set()
        if os.path.exists(POTFILE):
            try:
                with open(POTFILE, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if not line:
                            continue
                        parts = line.split(':')
                        if len(parts) >= 4:
                            cracked.append({
                                'bssid': parts[0], 'station': parts[1],
                                'ssid': parts[2], 'password': ':'.join(parts[3:])
                            })
                            cracked_ssids.add(parts[2])
            except Exception as e:
                logging.error(f"SilkDash: Error reading potfile: {e}")
        cracked_files = glob.glob(os.path.join(HANDSHAKE_DIR, '*.pcap.cracked'))
        for cf in cracked_files:
            try:
                basename = os.path.basename(cf).replace('.pcap.cracked', '')
                parts = basename.rsplit('_', 1)
                ssid = parts[0] if len(parts) == 2 else basename
                if ssid not in cracked_ssids:
                    with open(cf, 'r') as fh:
                        password = fh.read().strip()
                    if password:
                        bssid_raw = parts[1] if len(parts) == 2 else ''
                        bssid = ':'.join(bssid_raw[i:i+2] for i in range(0, len(bssid_raw), 2)) if bssid_raw else '??'
                        cracked.append({'bssid': bssid.upper(), 'station': '', 'ssid': ssid, 'password': password})
                        cracked_ssids.add(ssid)
            except Exception as e:
                logging.error(f"SilkDash: Error reading cracked file {cf}: {e}")
        return cracked

    def _get_system_info(self):
        info = {'cpu': 0, 'mem_used': 0, 'mem_total': 0, 'temp': 0, 'uptime': '??'}
        try:
            with open('/proc/loadavg', 'r') as f:
                info['cpu'] = min(100, round(float(f.read().split()[0]) * 25))
            with open('/proc/meminfo', 'r') as f:
                mi = {}
                for line in f:
                    p = line.split()
                    if len(p) >= 2:
                        mi[p[0].rstrip(':')] = int(p[1])
            info['mem_total'] = mi.get('MemTotal', 0) // 1024
            info['mem_used'] = info['mem_total'] - mi.get('MemAvailable', 0) // 1024
            try:
                with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
                    info['temp'] = round(int(f.read().strip()) / 1000, 1)
            except Exception:
                pass
            with open('/proc/uptime', 'r') as f:
                s = int(float(f.read().split()[0]))
                d, s = divmod(s, 86400)
                h, s = divmod(s, 3600)
                m = s // 60
                info['uptime'] = f"{d}d {h}h {m}m" if d else f"{h}h {m}m" if h else f"{m}m"
        except Exception as e:
            logging.error(f"SilkDash: Error reading system info: {e}")
        return info

    def on_webhook(self, path, request):
        if not path or path == '/' or path == '':
            resp = make_response(DASHBOARD_HTML)
            resp.headers['Content-Type'] = 'text/html'
            resp.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
            return resp
        if path == 'api/data':
            handshakes = self._get_handshakes()
            cracked = self._get_cracked()
            system = self._get_system_info()
            return jsonify({
                'total_handshakes': len(handshakes),
                'total_cracked': len(cracked),
                'handshakes': handshakes,
                'cracked': cracked,
                'system': system
            })
        return make_response('Not found', 404)
