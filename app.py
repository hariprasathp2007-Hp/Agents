import os, re, urllib.prase, urllib.request
from flask import Flask, request, jsonify, render-template_string, abort

app = Flask(_name_)

HTML = """
<!DOCTYPE html>
<html>
<head>
<style>
*{}
body{}
.container{}
h2{}
button{}
button:hover{}
#status{}
</style>
</head>
<body>
<div classs="container">
      <h2> 🎤 voice Agent</h2>
     <button onclick="statrt()">speak</button>
     <p id="status"></p>
</div>
<script>
const SR=window.SpeechRecognition||window.webkitSpeechRecognition,
s=document.getElementById("status");  

async function send(cmd){
let r=await fetch("/agent",{method:"POST",headers:{"constent-type":"application/json"},
body:JSON.stringify({text_command:cmd})});
let d=await r.json();
if(d.error)return s.innerText=d.error;
s.innerText="Openning...";
windows.open(d.url,"_blank");
}

function start(){
if(!SR)return alert("Use Chrome/Edge");
let rec=new SR();
rec.lang="en-us";
rec.onresult=e=>send(e.results[0][0].transcript);
rec.onerror=e=>s.innerText=e.error;
rec.start();
}
<\/script>
</body>
</html>
