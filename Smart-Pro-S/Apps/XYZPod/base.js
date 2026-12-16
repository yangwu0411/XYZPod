(() => {
    const shows = [
    [
        "忽左忽右",
        "5e4ee557418a84a0466737b7"
    ],
    [
        "故事FM",
        "5e280fad418a84a0461fb38b"
    ],
    [
        "日谈公园",
        "5e280faa418a84a0461f9ad8"
    ],
    [
        "声东击西",
        "5e2831ed418a84a046231c00"
    ],
    [
        "随机波动",
        "5e7cc741418a84a046b0c2bd"
    ],
    [
        "科技早知道",
        "5e74b52c418a84a046ecaceb"
    ]
];
    const locationId = () => location.pathname.split("/")[2];
    const isShow = () => location.pathname.startsWith("/podcast/");
    const isEpisode = () => location.pathname.startsWith("/episode/");
    const cards = () => [...document.querySelectorAll('a[href^="/episode/"]')];
    let selected = 0;
    let hint;
    let highlighted;
    let currentPath;

    function update() {
        if (!document.body) return;
        if (!hint?.isConnected) {
            hint = document.createElement("div");
            hint.style.cssText = "position:fixed;top:44px;left:50%;transform:translateX(-50%);z-index:2147483647;pointer-events:none;background:rgba(64,66,70,.68);color:white;white-space:nowrap;font:bold clamp(11px,1.8vw,15px)/1.4 sans-serif;border-radius:20px;padding:5px 13px;box-shadow:0 1px 4px #0001";
            document.body.appendChild(hint);
        }
        if (currentPath !== location.pathname) {
            currentPath = location.pathname;
            selected = 0;
            if (isShow()) {
                const last = sessionStorage.getItem("xyz-selected-" + locationId());
                selected = Math.max(0, cards().findIndex(a => a.pathname === last));
            }
        }
        hint.hidden = !isShow() && !isEpisode();
        if (isEpisode()) {
            hint.textContent = "← 返回选集　 START 播放 / 暂停　 L1 −15秒　 R1 +15秒";
            return;
        }
        if (!isShow()) return;
        const list = cards();
        const name = shows.find(s => s[1] === locationId())?.[0] || "小宇宙";
        hint.textContent = "◀  " + name + "  ▶　 ↑↓ 选集　START 打开　L1 选台　" +
            (list.length ? (selected + 1) + " / " + list.length : "加载中");
        if (!list.length || highlighted === list[selected]) return;
        if (highlighted) highlighted.style.removeProperty("outline");
        highlighted = list[selected];
        highlighted.style.outline = "3px solid #228fee";
        highlighted.style.borderRadius = "10px";
        highlighted.scrollIntoView({block: "center"});
        console.info("[xyz-list]", name, selected + 1, list.length);
    }

    window.addEventListener("keydown", event => {
        if (isEpisode() && event.key === "ArrowLeft") {
            event.preventDefault();
            event.stopImmediatePropagation();
            const parent = document.querySelector('a[href^="/podcast/"]');
            if (parent && history.length<2) location.replace(parent.href);
            else history.back();
            return;
        }
        if (isShow() && event.key==="PageUp") {event.preventDefault();event.stopImmediatePropagation();history.back();return;}
        if (!isShow() || !["ArrowLeft","ArrowRight","ArrowUp","ArrowDown","Enter"].includes(event.key)) return;
        event.preventDefault();
        event.stopImmediatePropagation();
        const list = cards();
        if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
            if (event.repeat) return;
            const index = shows.findIndex(s => s[1] === locationId());
            const next = (index + (event.key === "ArrowRight" ? 1 : -1) + shows.length) % shows.length;
            location.replace("/podcast/" + shows[next][1]);
        } else if (list.length && event.key === "Enter") {
            sessionStorage.setItem("xyz-selected-" + locationId(), list[selected].pathname);
            location.assign(list[selected].href);
        } else if (list.length) {
            selected = Math.max(0, Math.min(list.length - 1, selected + (event.key === "ArrowDown" ? 1 : -1)));
            update();
        }
    }, true);
    document.addEventListener("DOMContentLoaded", update);
    setInterval(() => {
        if (currentPath !== location.pathname || !hint?.isConnected || (isShow() && !highlighted?.isConnected))
            update();
    }, 750);
})();
(() => {
    const media = () => document.querySelector("audio");
    window.addEventListener("keydown", event => {
        if (!location.pathname.startsWith("/episode/")) return;
        const audio = media();
        const actions = { Enter: audio?.paused === false ? "暂停" : "播放",
            PageUp: "后退15秒", PageDown: "前进15秒" };
        const label = actions[event.key];
        if (!label) return;
        event.preventDefault();
        event.stopImmediatePropagation();
        const button = document.querySelector('button[aria-label="' + label + '"]');
        console.info("[xyz-key]", event.key, label, !!button);
        if (event.key !== "Enter" && audio?.currentSrc && Number.isFinite(audio.duration)) {
            const delta = event.key === "PageUp" ? -15 : 15;
            audio.currentTime = Math.min(audio.duration, Math.max(0, audio.currentTime + delta));
            console.info("[xyz-seek]", audio.currentTime);
            return;
        }
        if (button) button.click();
        else if (audio?.currentSrc) {
            if (event.key === "Enter") audio.paused ? audio.play() : audio.pause();
            else audio.currentTime = Math.max(0, audio.currentTime + (event.key === "PageUp" ? -15 : 15));
        }
    }, true);
})();
