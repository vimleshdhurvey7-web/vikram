import os
import sys
import time
import requests
from flask import Flask, request, jsonify, render_template_string
import urllib3

# SSL Warning ko ignore karne ke liye
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# ============================================
# API CONFIGURATION
# ============================================
API_KEY = "ANISH-EXPLOITS"  
API_URL = "https://vectraenexploits.onlinee.bond/osint/api.php"

# ============================================
# HTML FRONTEND (Cyber Blue 3D Theme)
# ============================================
HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>VIKRAM EXPLOITS - OSINT INTELLIGENCE</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;700;900&family=Rajdhani:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Rajdhani', 'Segoe UI', Arial, sans-serif;
            background: #030614;
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(0, 162, 255, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 85% 30%, rgba(0, 255, 255, 0.05) 0%, transparent 50%);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            overflow-x: hidden;
            color: #e0e0e0;
            -webkit-user-select: none;
            -moz-user-select: none;
            -ms-user-select: none;
            user-select: none;
        }
        * {
            -webkit-user-select: none;
            -moz-user-select: none;
            -ms-user-select: none;
            user-select: none;
        }
        input, textarea {
            -webkit-user-select: text;
            -moz-user-select: text;
            -ms-user-select: text;
            user-select: text;
        }

        /* ===== DISCLAIMER POPUP (3D Neon Cyber Style) ===== */
        .disclaimer-overlay {
            position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(2, 4, 12, 0.92); z-index: 9999;
            display: flex; justify-content: center; align-items: center; backdrop-filter: blur(15px);
        }
        .disclaimer-overlay.hidden { opacity: 0; visibility: hidden; transition: all 0.8s ease; }
        .disclaimer-overlay.hide-permanent { display: none !important; }
        .disclaimer-box {
            background: linear-gradient(145deg, rgba(8, 14, 30, 0.95), rgba(3, 8, 20, 0.98));
            border: 1px solid rgba(0, 162, 255, 0.3);
            border-radius: 20px; padding: 45px 40px; max-width: 520px; width: 92%;
            text-align: center; 
            box-shadow: 0 0 50px rgba(0, 162, 255, 0.15), inset 0 0 20px rgba(0, 162, 255, 0.05);
            animation: popIn 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            position: relative; overflow: hidden;
        }
        .disclaimer-box::before {
            content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%;
            background: radial-gradient(circle at center, rgba(0, 162, 255, 0.08) 0%, transparent 70%);
            animation: glowRotate 10s linear infinite; pointer-events: none;
        }
        @keyframes glowRotate { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        @keyframes popIn { 0% { transform: scale(0.85) translateY(40px); opacity: 0; } 100% { transform: scale(1) translateY(0); opacity: 1; } }
        .disclaimer-box .icon-big { font-size: 60px; margin-bottom: 10px; display: block; filter: drop-shadow(0 0 15px #00a2ff); }
        .disclaimer-box .brand-name { color: #00a2ff; font-size: 14px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; text-shadow: 0 0 10px rgba(0, 162, 255, 0.5); }
        .disclaimer-box h2 { color: #FFFFFF; font-size: 24px; font-weight: 800; margin: 5px 0 10px; font-family: 'Orbitron', sans-serif; }
        .disclaimer-box .divider { width: 60px; height: 2px; background: linear-gradient(90deg, transparent, #00a2ff, transparent); margin: 10px auto; border-radius: 10px; box-shadow: 0 0 10px #00a2ff; }
        .disclaimer-box .content { color: rgba(255,255,255,0.7); font-size: 14px; line-height: 1.9; margin-bottom: 20px; }
        .disclaimer-box .content strong { color: #00a2ff; text-shadow: 0 0 5px rgba(0, 162, 255, 0.5); }
        .disclaimer-box .btn-accept {
            padding: 14px 50px; background: transparent; border: 2px solid #00a2ff;
            border-radius: 50px; color: #00a2ff; font-size: 16px; font-weight: 700; cursor: pointer;
            transition: 0.3s; font-family: 'Orbitron', sans-serif; letter-spacing: 1px;
            position: relative; overflow: hidden; box-shadow: 0 0 15px rgba(0, 162, 255, 0.2), inset 0 0 10px rgba(0, 162, 255, 0.1);
        }
        .disclaimer-box .btn-accept:hover { background: #00a2ff; color: #030614; box-shadow: 0 0 30px rgba(0, 162, 255, 0.6); transform: scale(1.05); }
        .disclaimer-box .btn-accept i { margin-right: 10px; }

        /* ===== TOP CYBER BAR ===== */
        .tricolor-bar { width: 100%; height: 4px; display: flex; position: fixed; top: 0; left: 0; z-index: 1000; box-shadow: 0 0 15px rgba(0, 162, 255, 0.5); }
        .tricolor-bar .saffron { width: 50%; background: #00a2ff; }
        .tricolor-bar .white { width: 50%; background: #00ffff; }

        /* ===== TOP HEADER ===== */
        .top-header { width: 100%; background: rgba(3, 6, 20, 0.85); backdrop-filter: blur(10px); padding: 12px 0; margin-top: 4px; border-bottom: 1px solid rgba(0, 162, 255, 0.2); position: sticky; top: 4px; z-index: 999; }
        .top-header .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; }
        .top-header .gov-text { color: #00a2ff; font-size: 12px; font-weight: 700; letter-spacing: 1.5px; font-family: 'Orbitron', sans-serif; text-shadow: 0 0 10px rgba(0, 162, 255, 0.3); }
        .top-header .gov-text i { margin-right: 8px; color: #00ffff; }
        .top-header .gov-text span { color: #FFFFFF; margin: 0 10px; }
        .top-header .helpline { color: #00ffff; font-size: 12px; font-weight: 500; background: rgba(0, 162, 255, 0.1); padding: 5px 16px; border-radius: 20px; border: 1px solid rgba(0, 162, 255, 0.3); box-shadow: inset 0 0 10px rgba(0, 162, 255, 0.1); }
        .top-header .helpline i { color: #00a2ff; margin-right: 8px; }

        /* ===== MAIN HEADER ===== */
        .main-header { width: 100%; background: linear-gradient(135deg, rgba(3, 6, 20, 0.9) 0%, rgba(5, 12, 35, 0.9) 50%, rgba(3, 6, 20, 0.9) 100%); padding: 20px 0; border-bottom: 1px solid rgba(0, 162, 255, 0.4); box-shadow: 0 5px 30px rgba(0, 162, 255, 0.1); position: relative; overflow: hidden; }
        .main-header::after { content: ''; position: absolute; bottom: 0; left: 0; width: 100%; height: 1px; background: linear-gradient(90deg, transparent, #00a2ff, transparent); }
        .main-header .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px; }
        .main-header .logo-section { display: flex; align-items: center; gap: 18px; }
        .main-header .logo-img { width: 75px; height: 75px; border-radius: 50%; border: 2px solid #00a2ff; object-fit: cover; animation: logoFloat 3s ease-in-out infinite; background: #030614; padding: 3px; pointer-events: none; box-shadow: 0 0 20px rgba(0, 162, 255, 0.4); }
        @keyframes logoFloat { 0%, 100% { transform: translateY(0) scale(1); box-shadow: 0 0 20px rgba(0, 162, 255, 0.4); } 50% { transform: translateY(-5px) scale(1.03); box-shadow: 0 0 35px rgba(0, 162, 255, 0.7); } }
        .main-header .title-section h1 { color: #FFFFFF; font-size: 28px; font-weight: 900; letter-spacing: 1px; font-family: 'Orbitron', sans-serif; }
        .main-header .title-section h1 .brand { color: #00a2ff; font-weight: 900; text-shadow: 0 0 15px rgba(0, 162, 255, 0.5); }
        .main-header .title-section .sub-title { color: rgba(0, 162, 255, 0.5); font-size: 12px; letter-spacing: 3px; font-weight: 400; text-transform: uppercase; }
        .main-header .status-badge { display: flex; align-items: center; gap: 12px; background: rgba(0, 162, 255, 0.05); padding: 8px 20px; border-radius: 30px; border: 1px solid rgba(0, 162, 255, 0.2); box-shadow: inset 0 0 10px rgba(0, 162, 255, 0.05); }
        .main-header .status-badge .dot { width: 8px; height: 8px; border-radius: 50%; background: #00ffff; animation: dotPulse 1.5s ease-in-out infinite; box-shadow: 0 0 10px #00ffff; }
        @keyframes dotPulse { 0%, 100% { opacity: 1; transform: scale(1); box-shadow: 0 0 10px #00ffff; } 50% { opacity: 0.3; transform: scale(0.5); box-shadow: 0 0 2px #00ffff; } }
        .main-header .status-badge span { color: #00a2ff; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; font-family: 'Orbitron', sans-serif; }

        /* ===== MAIN CONTAINER ===== */
        .main-container { max-width: 580px; width: 100%; padding: 30px 20px; margin: 20px 0 40px; }

        /* ===== CARD (3D Glassmorphism Dark Mode) ===== */
        .card { 
            background: linear-gradient(145deg, rgba(8, 14, 30, 0.8), rgba(3, 8, 20, 0.9)); 
            backdrop-filter: blur(20px);
            border-radius: 20px; 
            box-shadow: 0 20px 50px rgba(0,0,0,0.5), inset 0 0 0 1px rgba(0, 162, 255, 0.15); 
            overflow: hidden; 
            border: 1px solid rgba(0, 162, 255, 0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease; 
        }
        .card:hover { transform: translateY(-5px); box-shadow: 0 30px 60px rgba(0,0,0,0.6), inset 0 0 0 1px rgba(0, 162, 255, 0.3), 0 0 40px rgba(0, 162, 255, 0.1); }
        
        .card-header { background: linear-gradient(135deg, rgba(0, 162, 255, 0.1), rgba(3, 6, 20, 0.8)); padding: 30px; border-bottom: 1px solid rgba(0, 162, 255, 0.2); text-align: center; position: relative; overflow: hidden; }
        .card-header::before { content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: radial-gradient(circle at center, rgba(0, 162, 255, 0.1) 0%, transparent 60%); animation: headerGlow 8s ease-in-out infinite; }
        @keyframes headerGlow { 0%, 100% { transform: translate(0, 0); } 25% { transform: translate(10%, 10%); } 75% { transform: translate(-10%, -10%); } }
        
        .card-header .badge-gov { display: inline-block; background: rgba(0, 162, 255, 0.15); padding: 5px 20px; border-radius: 30px; border: 1px solid rgba(0, 162, 255, 0.4); color: #00ffff; font-size: 10px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 15px; position: relative; z-index: 1; font-family: 'Orbitron', sans-serif; box-shadow: 0 0 15px rgba(0, 162, 255, 0.2); }
        .card-header .badge-gov i { margin-right: 6px; }
        
        .card-header .logo-icon { width: 90px; height: 90px; border-radius: 50%; border: 2px solid rgba(0, 162, 255, 0.5); object-fit: cover; margin: 0 auto 15px; display: block; animation: iconFloat 4s ease-in-out infinite; background: #030614; padding: 3px; pointer-events: none; box-shadow: 0 0 30px rgba(0, 162, 255, 0.3); }
        @keyframes iconFloat { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-6px) scale(1.05); } }
        
        .card-header .card-title { color: #FFFFFF; font-size: 26px; font-weight: 900; letter-spacing: 2px; position: relative; z-index: 1; font-family: 'Orbitron', sans-serif; }
        .card-header .card-title .highlight { color: #00a2ff; text-shadow: 0 0 15px rgba(0, 162, 255, 0.6); }
        .card-header .card-subtitle { color: rgba(255,255,255,0.4); font-size: 13px; letter-spacing: 2px; margin-top: 8px; position: relative; z-index: 1; }
        .card-header .card-subtitle i { color: #00ffff; margin-right: 6px; }
        
        .card-body { padding: 30px; }

        /* ===== FORM ===== */
        .form-group { margin-bottom: 20px; }
        .form-label { display: block; font-size: 12px; font-weight: 700; color: #00a2ff; margin-bottom: 10px; text-transform: uppercase; letter-spacing: 1.5px; font-family: 'Orbitron', sans-serif; }
        .form-label i { color: #00ffff; margin-right: 8px; }
        .input-group { display: flex; align-items: center; background: rgba(0, 0, 0, 0.4); border: 1px solid rgba(0, 162, 255, 0.3); border-radius: 12px; transition: all 0.3s ease; overflow: hidden; box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.5); }
        .input-group:focus-within { border-color: #00ffff; box-shadow: 0 0 20px rgba(0, 162, 255, 0.2), inset 0 0 10px rgba(0, 162, 255, 0.1); }
        .input-group .prefix { padding: 16px 14px 16px 20px; color: #00ffff; font-weight: 700; font-size: 14px; background: rgba(0, 162, 255, 0.1); border-right: 1px solid rgba(0, 162, 255, 0.2); min-width: 65px; text-align: center; font-family: 'Orbitron', sans-serif; text-shadow: 0 0 5px rgba(0, 255, 255, 0.5); }
        .input-group input { flex: 1; padding: 16px 20px; background: transparent; border: none; color: #FFFFFF; font-size: 18px; outline: none; font-family: 'Rajdhani', sans-serif; font-weight: 600; letter-spacing: 2px; }
        .input-group input::placeholder { color: rgba(255, 255, 255, 0.2); font-weight: 400; font-size: 14px; letter-spacing: 1px; }

        /* ===== STATUS ===== */
        .status-bar { display: flex; align-items: center; gap: 12px; padding: 8px 0 16px; font-size: 13px; color: #00a2ff; font-weight: 500; }
        .status-bar .dot { width: 8px; height: 8px; border-radius: 50%; background: #00ffff; animation: pulseDot 1.5s infinite; box-shadow: 0 0 10px #00ffff; }
        @keyframes pulseDot { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.3; transform: scale(0.5); } }
        .status-bar .dot.error { background: #ff3333; box-shadow: 0 0 10px #ff3333; }

        /* ===== BUTTON (Neon Cyber Style) ===== */
        .btn-search { 
            width: 100%; padding: 18px; 
            background: linear-gradient(135deg, #00a2ff, #0055ff); 
            border: none; border-radius: 12px; color: #FFFFFF; 
            font-size: 18px; font-weight: 700; cursor: pointer; 
            font-family: 'Orbitron', sans-serif; letter-spacing: 2px; 
            transition: all 0.3s ease; display: flex; justify-content: center; align-items: center; gap: 12px; 
            position: relative; overflow: hidden; 
            box-shadow: 0 10px 30px rgba(0, 162, 255, 0.3);
            text-shadow: 0 0 10px rgba(255, 255, 255, 0.5);
        }
        .btn-search::before { content: ''; position: absolute; top: 0; left: -100%; width: 100%; height: 100%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent); transition: left 0.6s ease; }
        .btn-search:hover:not(:disabled)::before { left: 100%; }
        .btn-search:hover:not(:disabled) { transform: translateY(-3px); box-shadow: 0 15px 40px rgba(0, 162, 255, 0.5); background: linear-gradient(135deg, #00ffff, #00a2ff); }
        .btn-search:active:not(:disabled) { transform: translateY(0) scale(0.98); }
        .btn-search:disabled { opacity: 0.5; cursor: not-allowed; transform: none; box-shadow: none; }
        .btn-search i { font-size: 20px; }

        /* ===== RESULT ===== */
        .result-box { margin-top: 25px; border: 1px solid rgba(0, 162, 255, 0.2); border-radius: 14px; overflow: hidden; display: none; background: rgba(0, 0, 0, 0.3); box-shadow: inset 0 0 20px rgba(0,0,0,0.5); }
        .result-box.show { display: block; animation: slideUp 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275); }
        @keyframes slideUp { 0% { opacity: 0; transform: translateY(20px) scale(0.97); } 100% { opacity: 1; transform: translateY(0) scale(1); } }
        
        .result-header { background: rgba(0, 162, 255, 0.05); padding: 14px 20px; border-bottom: 1px solid rgba(0, 162, 255, 0.15); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }
        .result-header .title { font-size: 12px; font-weight: 700; color: #00ffff; text-transform: uppercase; letter-spacing: 1px; font-family: 'Orbitron', sans-serif; }
        .result-header .title i { color: #00a2ff; margin-right: 8px; }
        .result-header .count { font-size: 11px; color: #00a2ff; background: rgba(0, 162, 255, 0.1); padding: 4px 14px; border-radius: 20px; font-weight: 700; border: 1px solid rgba(0, 162, 255, 0.2); }
        
        .result-item { display: flex; padding: 16px 20px; border-bottom: 1px solid rgba(255,255,255,0.05); transition: all 0.2s ease; }
        .result-item:hover { background: rgba(0, 162, 255, 0.05); }
        .result-item:last-child { border-bottom: none; }
        .result-item .label { color: #888; font-size: 11px; font-weight: 700; width: 35%; display: flex; align-items: center; gap: 10px; text-transform: uppercase; letter-spacing: 1px; }
        .result-item .label i { font-size: 14px; color: #00a2ff; width: 18px; }
        .result-item .value { color: #FFFFFF; font-size: 15px; font-weight: 500; width: 65%; text-align: right; word-break: break-word; font-family: 'Rajdhani', sans-serif; }
        .result-item .value.highlight { color: #00ffff; font-weight: 700; text-shadow: 0 0 8px rgba(0, 255, 255, 0.3); }
        .result-item .value.green { color: #00ff88; font-weight: 700; text-shadow: 0 0 8px rgba(0, 255, 136, 0.3); }
        .result-item .value.address { font-size: 14px; color: #ccc; line-height: 1.5; }

        /* ===== SECURITY BADGE ===== */
        .security-badge { margin-top: 20px; padding: 16px; background: rgba(0, 0, 0, 0.3); border-radius: 12px; display: flex; justify-content: center; align-items: center; gap: 20px; flex-wrap: wrap; border: 1px solid rgba(0, 162, 255, 0.1); }
        .security-badge .badge-item { display: flex; align-items: center; gap: 8px; font-size: 11px; color: #aaa; font-weight: 500; font-family: 'Rajdhani', sans-serif; letter-spacing: 0.5px; }
        .security-badge .badge-item i { color: #00ffff; font-size: 14px; }

        /* ===== SOCIAL MEDIA ===== */
        .social-section { margin-top: 20px; padding: 20px; background: rgba(0, 0, 0, 0.3); border-radius: 12px; text-align: center; border: 1px solid rgba(0, 162, 255, 0.1); }
        .social-section .social-title { font-size: 11px; color: #888; margin-bottom: 15px; font-weight: 700; text-transform: uppercase; letter-spacing: 2px; font-family: 'Orbitron', sans-serif; }
        .social-section .social-title i { color: #00a2ff; margin-right: 8px; }
        .social-buttons { display: flex; justify-content: center; gap: 15px; flex-wrap: wrap; }
        .social-btn { display: inline-flex; align-items: center; gap: 8px; padding: 10px 24px; border-radius: 50px; text-decoration: none; color: #fff; font-size: 13px; font-weight: 600; transition: all 0.3s ease; font-family: 'Orbitron', sans-serif; position: relative; overflow: hidden; letter-spacing: 1px; }
        .social-btn::before { content: ''; position: absolute; top: 0; left: -100%; width: 100%; height: 100%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent); transition: left 0.5s ease; }
        .social-btn:hover::before { left: 100%; }
        .social-btn:hover { transform: translateY(-3px); box-shadow: 0 10px 30px rgba(0,0,0,0.3); }
        .social-btn i { font-size: 18px; }
        .social-btn.instagram { background: linear-gradient(135deg, #833AB4, #FD1D1D, #F56040); }

        /* ===== JSON TOGGLE ===== */
        .json-toggle { margin-top: 15px; padding: 14px; background: transparent; border: 1px solid rgba(0, 162, 255, 0.2); border-radius: 10px; color: #00a2ff; font-size: 11px; font-weight: 700; cursor: pointer; width: 100%; transition: all 0.3s ease; display: flex; justify-content: center; align-items: center; gap: 8px; font-family: 'Orbitron', sans-serif; letter-spacing: 1px; }
        .json-toggle:hover { background: rgba(0, 162, 255, 0.05); border-color: #00ffff; color: #00ffff; box-shadow: 0 0 15px rgba(0, 162, 255, 0.1); }
        .json-toggle i { font-size: 14px; }
        
        .json-box { margin-top: 12px; background: rgba(0, 0, 0, 0.6); border-radius: 10px; padding: 15px; font-family: 'Courier New', monospace; font-size: 11px; color: #00ffff; display: none; max-height: 200px; overflow: auto; white-space: pre-wrap; word-break: break-all; line-height: 1.8; border: 1px solid rgba(0, 162, 255, 0.2); box-shadow: inset 0 0 10px rgba(0,0,0,0.8); }
        .json-box.show { display: block; animation: slideUp 0.3s ease; }
        .json-box::-webkit-scrollbar { width: 4px; }
        .json-box::-webkit-scrollbar-thumb { background: rgba(0, 162, 255, 0.3); border-radius: 4px; }

        /* ===== FOOTER ===== */
        .footer-section { width: 100%; background: #030614; border-top: 1px solid rgba(0, 162, 255, 0.2); padding: 30px 0; margin-top: 20px; position: relative; }
        .footer-section::before { content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 1px; background: linear-gradient(90deg, transparent, #00a2ff, transparent); }
        .footer-section .container { max-width: 1200px; margin: 0 auto; padding: 0 20px; text-align: center; }
        .footer-section .footer-links { display: flex; justify-content: center; gap: 25px; flex-wrap: wrap; margin-bottom: 20px; }
        .footer-section .footer-links a { color: #777; font-size: 12px; text-decoration: none; transition: all 0.3s ease; letter-spacing: 1px; font-weight: 500; font-family: 'Rajdhani', sans-serif; text-transform: uppercase; }
        .footer-section .footer-links a:hover { color: #00ffff; text-shadow: 0 0 10px rgba(0, 255, 255, 0.5); }
        .footer-section .footer-links a i { margin-right: 6px; color: #00a2ff; }
        .footer-section .copyright { color: #444; font-size: 11px; letter-spacing: 2px; font-weight: 300; font-family: 'Rajdhani', sans-serif; }
        .footer-section .copyright .brand-name { color: #00a2ff; font-weight: 700; }
        .footer-section .tricolor-footer { width: 100%; height: 2px; display: flex; margin-top: 20px; }
        .footer-section .tricolor-footer .saffron { width: 50%; background: #00a2ff; }
        .footer-section .tricolor-footer .white { width: 50%; background: #00ffff; }

        /* ===== RESPONSIVE ===== */
        @media (max-width: 768px) {
            .main-header .title-section h1 { font-size: 20px; }
            .main-header .title-section .sub-title { font-size: 9px; letter-spacing: 1.5px; }
            .main-header .logo-img { width: 55px; height: 55px; }
            .main-header .status-badge { padding: 6px 14px; }
            .main-header .status-badge span { font-size: 9px; }
            .top-header .gov-text { font-size: 10px; }
            .top-header .helpline { font-size: 10px; padding: 4px 12px; }
            .card-header .card-title { font-size: 22px; }
            .card-body { padding: 20px; }
            .card-header { padding: 25px 20px; }
            .card-header .logo-icon { width: 75px; height: 75px; }
            .result-item { flex-wrap: wrap; padding: 14px 16px; }
            .result-item .label { width: 100%; margin-bottom: 6px; }
            .result-item .value { width: 100%; text-align: left; }
            .security-badge { gap: 15px; padding: 14px; }
            .security-badge .badge-item { font-size: 10px; }
            .social-btn { padding: 8px 18px; font-size: 12px; }
            .social-btn i { font-size: 15px; }
            .disclaimer-box { padding: 30px 22px; }
            .disclaimer-box h2 { font-size: 20px; }
            .disclaimer-box .icon-big { font-size: 50px; }
            .disclaimer-box .content { font-size: 13px; }
            .footer-section .footer-links { gap: 15px; }
            .footer-section .footer-links a { font-size: 11px; }
            .input-group .prefix { font-size: 12px; min-width: 55px; padding: 14px 10px 14px 15px; }
        }
        @media (max-width: 480px) {
            .main-header .title-section h1 { font-size: 16px; }
            .main-header .logo-img { width: 45px; height: 45px; }
            .card-header .card-title { font-size: 18px; }
            .main-container { padding: 20px 12px; }
            .card-body { padding: 18px; }
            .result-item .value { font-size: 14px; }
            .social-buttons { gap: 10px; }
            .social-btn { padding: 8px 16px; font-size: 11px; }
            .top-header .container { flex-direction: column; text-align: center; }
            .card-header .logo-icon { width: 65px; height: 65px; }
        }

        /* ===== ERROR ===== */
        .error-text { color: #ff5555; font-size: 13px; padding: 8px 0; display: none; font-weight: 500; font-family: 'Rajdhani', sans-serif; letter-spacing: 0.5px; }
        .error-text.show { display: block; animation: shake 0.4s ease; text-shadow: 0 0 10px rgba(255, 85, 85, 0.5); }
        @keyframes shake { 0%, 100% { transform: translateX(0); } 25% { transform: translateX(-6px); } 75% { transform: translateX(6px); } }

        /* ===== SCROLLBAR ===== */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #030614; }
        ::-webkit-scrollbar-thumb { background: #0055ff; border-radius: 10px; }
        ::-webkit-scrollbar-thumb:hover { background: #00a2ff; }

        /* ===== DISABLE COPY ===== */
        img, svg, video { -webkit-user-drag: none; user-drag: none; pointer-events: none; }
    </style>
</head>
<body>

<!-- ===== DISCLAIMER POPUP ===== -->
<div class="disclaimer-overlay" id="disclaimerOverlay">
    <div class="disclaimer-box">
        <span class="icon-big">🛡️</span>
        <div class="brand-name">VIKRAM EXPLOITS</div>
        <h2>SECURITY DISCLAIMER</h2>
        <div class="divider"></div>
        <div class="content">
            This tool is for <strong>educational and security awareness</strong> purposes only.<br>
            All data is obtained from <strong>publicly available sources</strong>.<br><br>
            <i class="fas fa-link" style="color:#00a2ff;"></i> Use responsibly &amp; ethically.
        </div>
        <button class="btn-accept" onclick="acceptDisclaimer()">
            <i class="fas fa-check-circle"></i> I UNDERSTAND
        </button>
    </div>
</div>

<!-- ===== TOP CYBER BAR ===== -->
<div class="tricolor-bar">
    <div class="saffron"></div>
    <div class="white"></div>
</div>

<!-- ===== TOP HEADER ===== -->
<div class="top-header">
    <div class="container">
        <div class="gov-text">
            <i class="fas fa-shield-halved"></i>
            VIKRAM EXPLOITS <span>|</span> CYBER SECURITY DIVISION
        </div>
        <div class="helpline">
            <i class="fas fa-phone"></i> <strong>Helpline: +44 7783 525050</strong>
        </div>
    </div>
</div>

<!-- ===== MAIN HEADER ===== -->
<div class="main-header">
    <div class="container">
        <div class="logo-section">
            <img src="https://i.ibb.co/Xf3L7gXd/00000000e7048211abc19585d7017a49.png" alt="Vikram Exploits Logo" class="logo-img" draggable="false">
            <div class="title-section">
                <h1>
                    <span class="brand">VIKRAM</span> EXPLOITS
                </h1>
                <div class="sub-title">🔴 OSINT · INTELLIGENCE · SECURITY RESEARCH</div>
            </div>
        </div>
        <div class="status-badge">
            <div class="dot"></div>
            <span>SYSTEM ACTIVE</span>
        </div>
    </div>
</div>

<!-- ===== MAIN CONTAINER ===== -->
<div class="main-container">

    <div class="card">

        <!-- Card Header -->
        <div class="card-header">
            <div class="badge-gov">
                <i class="fas fa-lock"></i> SECURE · ENCRYPTED
            </div>
            <img src="https://i.ibb.co/Xf3L7gXd/00000000e7048211abc19585d7017a49.png" alt="Vikram Exploits Logo" class="logo-icon" draggable="false">
            <div class="card-title">
                <span class="highlight">OSINT</span> INTELLIGENCE
            </div>
            <div class="card-subtitle">
                <i class="fas fa-shield"></i>
                Phone Number Intelligence
            </div>
        </div>

        <!-- Card Body -->
        <div class="card-body">

            <!-- Form -->
            <form id="trackForm" onsubmit="return false;">
                <div class="form-group">
                    <label class="form-label" id="formLabel">
                        <i class="fas fa-phone"></i> Enter 10-Digit Mobile Number
                    </label>
                    <div class="input-group">
                        <span class="prefix" id="inputPrefix">+91</span>
                        <input type="tel" id="serviceInput" placeholder="Enter 10-digit phone number" maxlength="10" inputmode="numeric" value="">
                    </div>
                </div>

                <div class="status-bar">
                    <span class="dot" id="statusDot"></span>
                    <span id="statusText">Ready to search</span>
                </div>

                <div class="error-text" id="errorText">❌ Error message</div>

                <button type="button" class="btn-search" id="trackBtn" onclick="searchNow()">
                    <i class="fas fa-search"></i> SEARCH
                </button>
            </form>

            <!-- Result -->
            <div class="result-box" id="resultBox">
                <div class="result-header">
                    <div class="title">
                        <i class="fas fa-file-alt"></i> <span id="resultTitle">Details</span>
                    </div>
                    <div class="count">
                        <i class="fas fa-database"></i> <span id="recordCount">0</span> Record(s)
                    </div>
                </div>
                <div id="resultContent"></div>
            </div>

            <!-- Security Badge -->
            <div class="security-badge">
                <div class="badge-item"><i class="fas fa-lock"></i> SSL Secure</div>
                <div class="badge-item"><i class="fas fa-shield-halved"></i> Vikram Exploits</div>
                <div class="badge-item"><i class="fas fa-check-circle"></i> Verified</div>
                <div class="badge-item"><i class="fas fa-clock"></i> 24x7 Service</div>
            </div>

            <!-- Social Media -->
            <div class="social-section">
                <div class="social-title"><i class="fas fa-share-alt"></i> Connect With Vikram Exploits</div>
                <div class="social-buttons">
                    <a href="https://instagram.com/vimlesh_.c.r" target="_blank" class="social-btn instagram"><i class="fab fa-instagram"></i> Instagram</a>
                </div>
            </div>

            <!-- JSON Toggle -->
            <button class="json-toggle" onclick="toggleJson()">
                <i class="fas fa-code"></i> View Raw Data (JSON)
            </button>

            <div class="json-box" id="jsonBox"></div>

        </div>
    </div>

</div>

<!-- ===== FOOTER ===== -->
<div class="footer-section">
    <div class="container">
        <div class="footer-links">
            <a href="#"><i class="fas fa-info-circle"></i> About Vikram Exploits</a>
            <a href="#"><i class="fas fa-shield-halved"></i> Privacy Policy</a>
            <a href="#"><i class="fas fa-gavel"></i> Terms & Conditions</a>
            <a href="mailto:vimleshdhurvey03@gmail.com"><i class="fas fa-envelope"></i> Contact</a>
        </div>
        <div class="copyright">
            © 2024 <span class="brand-name">Vikram Exploits</span> · All Rights Reserved
        </div>
        <div class="tricolor-footer">
            <div class="saffron"></div>
            <div class="white"></div>
        </div>
    </div>
</div>

<!-- ===== JAVASCRIPT ===== -->
<script>
// ============================================
// DISCLAIMER - ONLY ONCE
// ============================================
(function() {
    if (sessionStorage.getItem('disclaimerShown') === 'true') {
        document.getElementById('disclaimerOverlay').classList.add('hide-permanent');
    }
})();

function acceptDisclaimer() {
    sessionStorage.setItem('disclaimerShown', 'true');
    document.getElementById('disclaimerOverlay').classList.add('hidden');
    setTimeout(function() {
        document.getElementById('disclaimerOverlay').classList.add('hide-permanent');
    }, 800);
}

// ============================================
// TOGGLE JSON
// ============================================
function toggleJson() {
    const box = document.getElementById('jsonBox');
    box.classList.toggle('show');
    if (box.classList.contains('show')) {
        box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
}

// ============================================
// CALL LOCAL PYTHON API
// ============================================
async function callAPI(query) {
    try {
        const url = `/api/search?query=${encodeURIComponent(query)}`;
        console.log('🔍 Calling Local API:', url);

        const response = await fetch(url);
        if (!response.ok) {
            throw new Error('HTTP error! status: ' + response.status);
        }
        const data = await response.json();
        console.log('📦 API Response:', data);
        return data;
    } catch (error) {
        console.error('❌ API Error:', error);
        return { status: 'error', message: error.message };
    }
}

// ============================================
// DISPLAY RESULTS
// ============================================
function displayResults(data) {
    const resultBox = document.getElementById('resultBox');
    const resultContent = document.getElementById('resultContent');
    const recordCount = document.getElementById('recordCount');
    const resultTitle = document.getElementById('resultTitle');
    const jsonBox = document.getElementById('jsonBox');
    const errorText = document.getElementById('errorText');

    jsonBox.textContent = JSON.stringify(data, null, 2);

    if (data.status === 'error') {
        resultBox.classList.remove('show');
        errorText.textContent = '❌ ' + (data.message || 'API Error');
        errorText.classList.add('show');
        return;
    }

    let results = [];
    if (data.data) {
        if (Array.isArray(data.data)) {
            results = data.data;
        } else if (typeof data.data === 'object' && data.data !== null) {
            results = [data.data];
        }
    } else if (Array.isArray(data)) {
        results = data;
    } else if (typeof data === 'object' && data !== null) {
        results = [data];
    }

    results = results.filter(item => item !== null && item !== undefined);

    if (results.length > 0) {
        recordCount.textContent = results.length;
        resultTitle.textContent = '📱 Phone Number Details';

        let html = '';
        const info = results[0];

        const fieldMap = [
            { keys: ['name', 'full_name', 'customer_name', 'person_name', 'user_name'], icon: 'fa-user', label: 'Full Name', class: 'highlight' },
            { keys: ['fname', 'father_name', 'fathers_name', 'guardian_name'], icon: 'fa-user-tie', label: 'Father\\'s Name', class: '' },
            { keys: ['num', 'phone', 'mobile', 'phone_number', 'number', 'contact'], icon: 'fa-phone', label: 'Phone Number', class: 'highlight' },
            { keys: ['address', 'permanent_address', 'current_address', 'residence_address', 'addr'], icon: 'fa-map-pin', label: 'Address', class: 'address' },
            { keys: ['circle', 'network', 'operator', 'service_provider', 'carrier'], icon: 'fa-signal', label: 'Network Circle', class: '' },
            { keys: ['email', 'email_id', 'mail', 'email_address'], icon: 'fa-envelope', label: 'Email', class: '' },
            { keys: ['alt', 'alternate_phone', 'alternate_number', 'phone2'], icon: 'fa-phone-plus', label: 'Alternate Number', class: '' },
            { keys: ['aadhar', 'aadhaar', 'uid'], icon: 'fa-id-card', label: 'Aadhaar Number', class: 'green' }
        ];

        let foundFields = 0;
        for (const field of fieldMap) {
            let value = null;
            for (const key of field.keys) {
                if (info[key] && info[key] !== 'null' && info[key] !== 'N/A' && info[key] !== '') {
                    value = info[key];
                    break;
                }
            }
            if (value !== null) {
                html += '<div class="result-item">';
                html += '<span class="label"><i class="fas ' + field.icon + '"></i> ' + field.label + '</span>';
                html += '<span class="value ' + field.class + '">' + value + '</span>';
                html += '</div>';
                foundFields++;
            }
        }

        if (foundFields === 0) {
            html += '<div class="result-item"><span class="label"><i class="fas fa-info-circle"></i> Data</span><span class="value">' + JSON.stringify(info, null, 2) + '</span></div>';
        }

        resultContent.innerHTML = html;
        resultBox.classList.add('show');
        errorText.classList.remove('show');
    } else {
        resultBox.classList.remove('show');
        errorText.textContent = '❌ No data found!';
        errorText.classList.add('show');
    }
}

// ============================================
// SEARCH FUNCTION
// ============================================
async function searchNow() {
    const input = document.getElementById('serviceInput');
    const value = input.value.trim();
    const statusText = document.getElementById('statusText');
    const statusDot = document.getElementById('statusDot');
    const trackBtn = document.getElementById('trackBtn');
    const errorText = document.getElementById('errorText');

    const isValid = /^[0-9]{10}$/.test(value);
    if (!isValid) {
        errorText.textContent = '⚠️ Please enter a valid 10-digit phone number!';
        errorText.classList.add('show');
        return;
    }
    errorText.classList.remove('show');

    trackBtn.disabled = true;
    trackBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> SEARCHING...';
    statusText.textContent = '🔍 Searching...';
    statusDot.className = 'dot';

    document.getElementById('resultBox').classList.remove('show');

    try {
        const data = await callAPI(value);
        displayResults(data);

        if (data.status === 'success' || data.status === undefined) {
            statusText.textContent = '✅ Search completed successfully';
            statusDot.className = 'dot';
        } else if (data.status === 'error') {
            statusText.textContent = '❌ ' + (data.message || 'API Error');
            statusDot.className = 'dot error';
        } else {
            statusText.textContent = '⚠️ Search completed with warnings';
            statusDot.className = 'dot';
        }
    } catch (error) {
        console.error('Search Error:', error);
        statusText.textContent = '❌ Connection error';
        statusDot.className = 'dot error';
        errorText.textContent = '❌ Network error. Please try again.';
        errorText.classList.add('show');
    }

    trackBtn.disabled = false;
    trackBtn.innerHTML = '<i class="fas fa-search"></i> SEARCH';
}

// ============================================
// EVENT LISTENERS
// ============================================
document.getElementById('serviceInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        e.preventDefault();
        searchNow();
    }
});

document.getElementById('serviceInput').addEventListener('input', function(e) {
    this.value = this.value.replace(/[^0-9]/g, '');
});

document.getElementById('serviceInput').addEventListener('paste', function(e) {
    setTimeout(function() {
        const val = document.getElementById('serviceInput').value.trim();
        if (val.length === 10) {
            searchNow();
        }
    }, 100);
});

document.addEventListener('contextmenu', function(e) {
    e.preventDefault();
    return false;
});

document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && (e.key === 'c' || e.key === 'v' || e.key === 's' || e.key === 'p' || e.key === 'u')) {
        e.preventDefault();
        return false;
    }
    if (e.key === 'F12') {
        e.preventDefault();
        return false;
    }
});

document.addEventListener('dragstart', function(e) {
    e.preventDefault();
    return false;
});

console.log('✅ Vikram Exploits OSINT Intelligence Loaded Successfully');
</script>

</body>
</html>
"""

# ============================================
# PYTHON BACKEND (ROUTES)
# ============================================

@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@app.route('/api/search')
def api_search():
    query = request.args.get('query', '').strip()

    if not query or not query.isdigit() or len(query) != 10:
        return jsonify({'status': 'error', 'message': 'Invalid phone number. Please enter 10 digits.'})

    try:
        # Calling external API from Python (Bypasses CORS & Server block)
        target_url = f"{API_URL}?key={API_KEY}&type=number&num={query}"

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

        # PROXY ADD KIYA HAI TAAKI VERCEL KA IP BLOCK BYPASS HO SAKE
        proxies = {
            "http": "http://8.219.97.248:80",
            "https": "http://8.219.97.248:80"
        }

        # TIMEOUT 15 SE BADHAKAR 45 KAR DIYA HAI
        response = requests.get(target_url, headers=headers, proxies=proxies, timeout=180, verify=False)

        if response.status_code == 200:
            return jsonify(response.json())
        else:
            return jsonify({
                'status': 'error',
                'message': f'API Error: HTTP {response.status_code}'
            })

    except requests.exceptions.RequestException as e:
        return jsonify({
            'status': 'error',
            'message': f'Connection Failed: {str(e)}'
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Unexpected Error: {str(e)}'
        })

# Vercel ke liye app.run ki zaroorat nahi hoti, isliye niche wala code hata diya gaya hai.
