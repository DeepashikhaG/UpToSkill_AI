document.getElementById("generateBtn").onclick = async () => {
    const res = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            course: "HTML",
            topic: "Introduction to HTML",
            celebrity: "salman"
        })
    });

    const data = await res.json();
    if (data.error) {
        alert(data.error);
        return;
    }

    const video = document.getElementById("video");
    const track = document.getElementById("cc");

    video.src = "http://127.0.0.1:8000" + data.video;
    track.src = "http://127.0.0.1:8000" + data.subtitles;

    video.load();
    video.play();
};
