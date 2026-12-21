"""Launch with mdph-recon web. Measurements and results stay in the local session."""
import html
import os
from pathlib import Path

import numpy as np
import streamlit as st
import torch

from mdph_pnp.app.experiment import (
    DEFAULT_CACHE, METHODS, NETWORKS, Config, archive, compare, display_image, heatmap,
)
from mdph_pnp.app.inputs import CACHED, LABELS, acquire

st.set_page_config(page_title="MDPH-PnP · 计算成像实验室", layout="wide", initial_sidebar_state="expanded")
st.html("""
<style>
[data-testid="stHeader"] {background:transparent}
[data-testid="stMainBlockContainer"] {padding:2.3rem 3.6vw 4rem;max-width:1590px;}
[data-testid="stSidebar"] {border-right:1px solid #dfe7eb}
[data-testid="stSidebarUserContent"] {padding-top:1.6rem;}
[data-testid="stSidebar"] [data-testid=stVerticalBlock]{gap:.72rem}
[data-testid="stSidebar"] label p{font-weight:600; font-size:14px;}
[data-testid="stSidebar"] button[kind="primary"]{font-weight:bold;padding:9px}
.st-key-panels [data-testid="stImage"] img {border-radius:6px;border:1px solid #d5d9d8;}
.brand {display:flex;gap:12px;align-items:center;font-size:22px;letter-spacing:-.045em;font-weight:720;padding-bottom:12px;border-bottom:1px solid #c7d5d9}
.brandmark {width:30px;height:30px;display:grid;grid-template-columns:repeat(3,8px);gap:3px;transform:rotate(-13deg)}
.brandmark i {border-radius:50%;background:#08766e}
.brandmark i:nth-child(2n){background:#5ba497}.brandmark i:nth-child(4n){background:#e59052}
.cap {color:#14796c;font-size:13px;font-weight:650;letter-spacing:.08em}
.heading {font-size:clamp(26px,2.7vw,38px);font-weight:720;letter-spacing:-.04em;line-height:1.4;margin:3px 0 8px}
.context {color:#506878;font-size:14px;margin:2px 0 7px}
.method {border-top:2px solid #abc1ce;padding-top:11px;font-size:16px;font-weight:660;}
.method.accent {border-color:#04776d;color:#037269}
.labelrow{display:flex;flex-wrap:wrap;gap:8px 15px;align-items:baseline;font-size:13px;color:#537183;font-variant-numeric:tabular-nums}
.labelrow strong{font-size:24px;color:#122d40;font-weight:670;letter-spacing:-.03em}
.labelrow em {font-size:13px;font-style:normal;color:#506878}
.note {padding:17px 20px;border-radius:7px;background:#e5f2ee;color:#126A5C;font-size:14px;line-height:1.6;}
.legend {display:inline-block;width:130px;height:10px;border-radius:2px;background:linear-gradient(to right,#0a142a,#1a4b6f,#23b2a8,#fcd475,#f86644)}
@media (max-width:700px) {[data-testid="stMainBlockContainer"]{padding-top:3rem}}
</style>""")

CACHE = Path(os.environ.get("MDPH_CACHE", DEFAULT_CACHE))
STARTUP_NET = st.session_state.setdefault(
    "startup_net", "ffdnet" if (CACHE / "ffdnet_gray.pth").exists() else "bilateral"
)
SOURCES = {"camera": "摄影样片", "phantom": "Shepp–Logan 体模",
           "reference": "上传原图并模拟", "observed": "上传已有观测"}
for family, record in CACHED.items():
    if (CACHE / "references" / record["filename"]).is_file():
        SOURCES[family] = {"ixi": "IXI 脑 MRI", "lodopab": "LoDoPaB 胸部 CT"}[family]
SOURCE_RULES = {
    "ixi": "IXI 开发样本。真实脑部切片，按选定模型模拟观测。",
    "lodopab": "LoDoPaB 开发样本。真实胸部 CT 切片，重新模拟观测。",
    "camera": "内置灰度摄影样片，生成可复现的观测。",
    "phantom": "数值体模，用于检验采样与重建机制。",
    "reference": "居中裁为正方形并缩放。参考图仅参与生成观测与离线评分。",
    "observed": "直接使用观测。界面显示实际耗时和调用次数。",
}
NOTES = {
    "kspace": "单线圈、实值图像、正交归一 FFT，直流位于左上角。推荐含 y 和 mask 的 NPZ。复数 NPY 按非零项推断掩码。",
    "sr2": "高斯核 σ = 1.2 像素，循环边界，从左上角开始隔点下采样。",
    "blur": "13 × 13 高斯核，σ = 2 像素，循环边界。",
    "motion": "17 像素运动核，方向 30°，循环边界。",
    "radial4": "单线圈径向采样，NUFFT 近似，近端步用热启动共轭梯度。",
    "radial8": "单线圈径向采样，NUFFT 近似，近端步用热启动共轭梯度。",
    "mri": "单线圈实值模型，变密度采样，加入复高斯噪声。",
    "ct": "对参考图数值投影。每次近端步使用热启动共轭梯度。",
}


def settings():
    st.html('<div class="brand"><span class="brandmark">' + '<i></i>' * 9 + '</span>MDPH-PnP</div>')
    source = st.selectbox("图像来源", SOURCES.keys(), format_func=SOURCES.get)
    st.caption(SOURCE_RULES[source])
    mri = ["mri4", "mri8", "radial4", "radial8"]
    ct = ["ct30", "ct60"]
    photo = ["blur", "motion", "sr2"]
    options = {"observed": photo + ["kspace"], "phantom": mri + ct + photo,
               "ixi": mri, "lodopab": ct}.get(source, photo + mri + ct)
    task = st.selectbox("成像模型", options, format_func=LABELS.get)
    st.caption(NOTES.get(task, NOTES["ct" if task.startswith("ct") else "mri"]))
    upload = None
    if source in ("reference", "observed"):
        types = ["npy", "npz"] if task == "kspace" else ["png", "jpg", "jpeg", "tif", "tiff"]
        if source == "reference":
            types.append("npy")
        upload = st.file_uploader("单张灰度切片或照片" if task != "kspace" else "零填充 k 空间",
                                  type=types, max_upload_size=16)
    net = st.selectbox("去噪先验", list(NETWORKS), index=list(NETWORKS).index(STARTUP_NET),
                       format_func=NETWORKS.get)
    if net == "diffusion":
        st.caption("DDPM 训练于 CIFAR-10，演示使用 32 × 32 的单步去噪。")
    elif net in ("dncnn", "dncnn2", "spectral"):
        st.caption("固定噪声级网络会忽略 σ。该值仍影响 HQS 的数据项权重。首次使用需下载。")
    elif net != "bilateral":
        st.caption("首次使用将下载模型权重。")
    budget = st.select_slider("每种方法的调用预算 NFE", [5, 8, 12, 15, 16, 25, 50], value=8)
    noise = st.slider("观测噪声标准差" if source != "observed" else "观测噪声估计值",
                      .001, .1, .01, .001, format="%.3f")
    with st.expander("分辨率及求解参数"):
        size = 128
        if source != "observed":
            sizes = [256, 128, 320, 64, 512] if source in CACHED else [128, 256, 320, 64, 512]
            size = st.selectbox("重建边长（像素）", [32] if net == "diffusion" else sizes)
        lam = st.number_input("数据项权重 λ", .01, 1000., 4., step=.5)
        sigma = st.number_input("去噪噪声级 σ", .001, .3, .03, step=.005, format="%.3f")
        hybrid = st.checkbox("MDPH 加入 Anderson 混合（5 步）")
        separate = st.checkbox("分别设置自适应预算和 HQS 乘子")
        adaptive_budget = hqs_lam = None
        if separate:
            adaptive_budget = st.number_input("自适应组 NFE", 1, budget, max(1, 3 * budget // 4))
            hqs_lam = st.number_input("HQS 乘子", .01, 1000., 4., step=.5)
        device = st.selectbox("计算设备", ["cpu", "cuda"] if torch.cuda.is_available() else ["cpu"])
        seed = st.number_input("随机种子", 0, 2**31-1, 42)
    missing = source in ("reference", "observed") and upload is None
    clicked = st.button("运行并排重建", type="primary", width="stretch", disabled=missing)
    return clicked, source, task, size, seed, upload, Config(net, budget, lam, sigma, noise, device, hybrid, adaptive_budget, hqs_lam)


def display(run):
    info = run.info
    acq, cfg, metrics = info["acquisition"], info["config"], info["metrics"]
    key_adaptive = "hybrid" if cfg["hybrid"] else "mdph"
    display_methods = dict(METHODS)
    if cfg["hybrid"]:
        del display_methods["mdph"]
        display_methods["hybrid"] = "MDPH-PnP + AA5"
    ref = run.images.get("reference")
    observed = acq["source"] == "observed"
    badge = "已有观测" if observed else "模拟观测"
    st.html(f'<div class="cap">计算成像实验室 &nbsp; / &nbsp; {badge}</div>'
            f'<div class="heading">{LABELS[acq["task"]]} · 重建对比</div>'
            f'<div class="context">{SOURCES[acq["source"]]}　·　{acq["size"]} × {acq["size"]}　·　'
            f'{NETWORKS[cfg["denoiser"]]}　·　{cfg["device"].upper()}　·　基线 {cfg["budget"]} NFE　/　自适应 {cfg["adaptive_budget"] or cfg["budget"]} NFE</div>')
    if "record" in acq:
        st.caption(acq["record"]["attribution"])
    if acq.get("mask") == "inferred_nonzero":
        st.warning("已将非零频点视为采样位置。若实测零也有意义，请使用显式掩码 NPZ。")
    if observed or ref is None:
        st.caption("未提供配对参考图，无法计算参考图指标和误差热力图。")
        heat = False
    else:
        heat = st.segmented_control("显示内容", ["重建图", "绝对误差"], default="重建图",
                                    selection_mode="single", required=True,
                                    label_visibility="collapsed") == "绝对误差"
    title = ("零填充初图" if acq["task"].startswith("mri") or acq["task"] == "kspace" else
             "密度补偿初图" if acq["task"].startswith("radial") else
             "投影初图" if acq["task"].startswith("ct") else
             "低分辨率初图" if acq["task"] == "sr2" else "原始观测")
    with st.container(key="panels"):
        for col, (key, method) in zip(st.columns(4, gap="medium"),
                                      {"observation": title, **display_methods}.items()):
            with col:
                row = metrics[key]
                img = run.images[key]
                cls = "method accent" if key == key_adaptive else "method"
                st.html(f'<div class="{cls}">{method}</div>')
                if np.isfinite(img).all():
                    pixels = heatmap(img, ref) if heat else display_image(img)
                    st.image(pixels, width="stretch", output_format="PNG", alt=method)
                if row.get("status") in ("diverged", "nonfinite"):
                    st.error("残差超限，已终止" if row["status"] == "diverged" else "出现非有限值")
                if "psnr_db" in row:
                    psnr = "∞" if row["psnr_db"] == "infinity" else f'{row["psnr_db"]:.2f}'
                    st.html(f'<div class="labelrow"><strong>{psnr} <em>dB</em></strong>'
                            f'<span>SSIM {row["ssim"]:.3f}</span></div>')
                if observed and row.get("data_residual_rms") is not None:
                    st.html(f'<div class="labelrow">测量残差 RMS {row["data_residual_rms"]:.3g}</div>')
                if "nfe" in row:
                    st.html(f'<div class="labelrow">{row["nfe"]} NFE　·　{row["elapsed_ms"]:.1f} ms</div>')
                else:
                    st.caption("重建前的图像域初值")
    if heat:
        st.html('<div class="context">绝对误差　0　<span class="legend"></span>　≥ 0.20</div>')
    history = metrics[key_adaptive]["history"]
    over = sum((h["alpha"] or 0) > 2 for h in history)
    rejected = sum(h["rejected"] for h in history)
    st.html(f'<div class="note">{display_methods[key_adaptive]} 提出过 {over} 次 α &gt; 2 的更新，触发 {rejected} 次回退。'
            '　全部回退调用计入 NFE。单次耗时包含求解、控制与同步。</div>')
    chart, save = st.columns([3, 1], vertical_alignment="center")
    with chart:
        st.markdown("#### " + display_methods[key_adaptive] + " 迭代轨迹")
    with save:
        st.download_button("下载结果与日志", archive(run), file_name="mdph-run.zip",
                           mime="application/zip", width="stretch")
    alpha_col, residual_col = st.columns(2)
    for col, key, label, color in ((alpha_col, "alpha", "松弛因子 α", "#08776B"),
                                    (residual_col, "residual", "残差范数 ‖r‖₂", "#497CA3")):
        with col:
            st.line_chart({"NFE": [h["nfe"] for h in history], label: [h[key] for h in history]},
                          x="NFE", y=label, color=color, height=170, width="stretch")
    with st.expander("查看参考图、观测与逐步记录"):
        a, b = st.columns(2)
        if ref is not None:
            a.image(display_image(ref), caption="离线评分参考图", width="stretch")
        measurement = run.images["y"]
        if np.iscomplexobj(measurement):
            if not acq["task"].startswith("radial"):
                measurement = np.fft.fftshift(measurement)
            measurement = np.log1p(np.abs(measurement))
        lo, hi = measurement.min(), measurement.max()
        b.image(display_image((measurement-lo)/max(float(hi-lo), 1e-8)),
                caption="原观测预览，复数显示对数幅值，亮度按范围拉伸", width="stretch")
        st.dataframe(history, hide_index=True)
        st.json({"acquisition": acq, "config": cfg})
    st.caption("研究演示。PSNR 和 SSIM 按 [0,1] 显示范围离线计算。下载包含原始数值。"
               "此处为单次顺序执行，论文计时请使用基准脚本。")


def main():
    with st.sidebar:
        clicked, source, task, size, seed, upload, config = settings()
    first = "last_run" not in st.session_state
    if clicked or first and source == "camera" and config.denoiser == STARTUP_NET:
        try:
            with st.spinner("正在生成观测并运行三组重建…"):
                obs = acquire(source, task, size, config.noise, seed, config.device,
                              upload.getvalue() if upload else None, cache=CACHE)
                result = compare(obs, config, CACHE)
                st.session_state.last_run = result
                st.session_state.last_request = (source, task, size, seed, config, getattr(upload, "file_id", None))
        except Exception as exc:
            st.error(f"重建失败　{html.escape(str(exc))}")
            return
    request = (source, task, size, seed, config, getattr(upload, "file_id", None))
    if st.session_state.get("last_request") != request:
        st.info("请在侧栏选择输入和成像模型，然后点击「运行并排重建」。")
        return
    display(st.session_state.last_run)


main()
