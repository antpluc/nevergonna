import streamlit as st
import base64

st.set_page_config(layout="wide")

# Leer video
with open("never_gonna.mp4", "rb") as f:
    video_bytes = f.read()

video_base64 = base64.b64encode(video_bytes).decode()

html_code = f"""
<!DOCTYPE html>
<html>

<head>

<style>

body {{
    margin: 0;
    background: black;
    overflow: hidden;
}}

#ascii {{
    white-space: pre;
    font-family: monospace;
    font-size: 14px;
    line-height: 14px;
    color: white;

    width: 100vw;
    height: 100vh;

    display: flex;
    justify-content: center;
    align-items: center;
}}

button {{
    position: fixed;
    top: 20px;
    left: 20px;

    z-index: 999;

    padding: 12px 24px;

    background: white;
    border: none;

    cursor: pointer;

    font-size: 18px;
    font-weight: bold;
}}

</style>

</head>

<body>

<button id="controlBtn" onclick="controlVideo()">
START
</button>

<video id="video" style="display:none">

    <source
        src="data:video/mp4;base64,{video_base64}"
        type="video/mp4">

</video>

<div id="ascii"></div>

<script>

const video = document.getElementById("video");
const ascii = document.getElementById("ascii");
const button = document.getElementById("controlBtn");

const canvas = document.createElement("canvas");
const ctx = canvas.getContext("2d");

const ASCII = "@#S%?*+;:,. ";

canvas.width = 180;
canvas.height = 60;

let started = false;
let paused = false;

function controlVideo() {{

    if(!started) {{

        video.play();

        started = true;
        paused = false;

        button.innerText = "PAUSE";

        render();

        return;
    }}

    if(!paused) {{

        video.pause();

        paused = true;

        button.innerText = "RESUME";

    }}

    else {{

        video.play();

        paused = false;

        button.innerText = "PAUSE";
    }}
}}

document.addEventListener("keydown", (e) => {{

    if(e.code === "Space") {{

        e.preventDefault();

        controlVideo();
    }}
}});

video.addEventListener("ended", () => {{

    video.currentTime = 0;

    started = false;
    paused = false;

    button.innerText = "RESTART";
}});

function render() {{

    if(video.ended) return;

    if(!paused) {{

        ctx.drawImage(
            video,
            0,
            0,
            canvas.width,
            canvas.height
        );

        const frame = ctx.getImageData(
            0,
            0,
            canvas.width,
            canvas.height
        );

        let text = "";

        for(let y = 0; y < canvas.height; y++) {{

            for(let x = 0; x < canvas.width; x++) {{

                const i = (y * canvas.width + x) * 4;

                const r = frame.data[i];
                const g = frame.data[i + 1];
                const b = frame.data[i + 2];

                const gray = (r + g + b) / 3;

                const index = Math.floor(
                    gray / 255 * (ASCII.length - 1)
                );

                text += ASCII[index];
            }}

            text += "\\n";
        }}

        ascii.textContent = text;
    }}

    requestAnimationFrame(render);
}}

</script>

</body>
</html>
"""

st.components.v1.html(
    html_code,
    height=1000
)
