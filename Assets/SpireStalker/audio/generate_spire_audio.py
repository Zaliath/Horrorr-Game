import os
import wave
import numpy as np
from scipy.signal import butter, sosfilt, lfilter

OUT_DIR = r"C:\Users\justh\OneDrive\Documents\GitHub\Horrorr-Game\Assets\SpireStalker\audio"
SR = 44100


def write_wav(filename: str, samples: np.ndarray):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    peak = np.max(np.abs(samples))
    if peak > 1e-6:
        samples = samples / peak * 0.94
    data = (np.clip(samples, -0.99, 0.99) * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(data.tobytes())
    print(f"[WAV] {path} ({os.path.getsize(path)/1024:.1f} KB, {len(samples)/SR:.2f}s)")


def bp_filter(x: np.ndarray, lo: float, hi: float, order: int = 3) -> np.ndarray:
    nyq = SR * 0.5
    sos = butter(order, [max(20.0, lo) / nyq, min(nyq - 100.0, hi) / nyq], btype="bandpass", output="sos")
    return sosfilt(sos, x)


def lp_filter(x: np.ndarray, cutoff: float, order: int = 3) -> np.ndarray:
    sos = butter(order, min(SR * 0.48, cutoff) / (SR * 0.5), btype="lowpass", output="sos")
    return sosfilt(sos, x)


def hp_filter(x: np.ndarray, cutoff: float, order: int = 2) -> np.ndarray:
    sos = butter(order, max(20.0, cutoff) / (SR * 0.5), btype="highpass", output="sos")
    return sosfilt(sos, x)


def forest_reverb(x: np.ndarray, wet: float = 0.28) -> np.ndarray:
    out = x.copy()
    taps = [(0.031, 0.34), (0.067, 0.26), (0.113, 0.21), (0.179, 0.16), (0.251, 0.11), (0.347, 0.07)]
    rev = np.zeros_like(x)
    for d_sec, gain in taps:
        d = int(d_sec * SR)
        if d < len(x):
            rev[d:] += x[:-d] * gain
    rev = lp_filter(rev, 3200.0, order=2)
    return out * (1.0 - wet * 0.35) + rev * wet


def biquad_bandpass_tv(x: np.ndarray, freqs: np.ndarray, q: float) -> np.ndarray:
    """Chunked time-varying resonant formant filter (64-sample blocks) for realistic moving vocal tract."""
    out = np.zeros_like(x)
    block = 128
    z1 = 0.0
    z2 = 0.0
    for start in range(0, len(x), block):
        end = min(len(x), start + block)
        fc = float(np.clip(freqs[(start + end) // 2], 40.0, SR * 0.45))
        w0 = 2.0 * np.pi * fc / SR
        alpha = np.sin(w0) / (2.0 * q)
        b0 = alpha
        b1 = 0.0
        b2 = -alpha
        a0 = 1.0 + alpha
        a1 = -2.0 * np.cos(w0)
        a2 = 1.0 - alpha
        b = np.array([b0 / a0, b1 / a0, b2 / a0])
        a = np.array([1.0, a1 / a0, a2 / a0])
        seg, zf = lfilter(b, a, x[start:end], zi=[z1, z2])
        out[start:end] = seg
        z1, z2 = float(zf[0]), float(zf[1])
    return out


def build_spire_roar():
    """3.1s raw, organic, slightly lower-pitched (~7% deeper) nightmare predator shriek-roar."""
    dur = 3.10
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(40999)

    # 1. Build chaotic, jittered glottal pulse train (real vocal cords screaming at ~218 Hz / 436 Hz bifurcation!)
    # Smooth macro pitch arc: sharp bark onset -> high strained shriek -> descending raspy growl tail
    base_f0 = np.where(
        t < 0.20,
        155.0 + 75.0 * (t / 0.20),
        228.0 - 52.0 * np.clip((t - 0.85) / 1.95, 0.0, 1.0) + 18.0 * np.exp(-((t - 1.35) ** 2) / 0.09),
    )
    # Slow organic drift + erratic jitter
    drift = 1.0 + 0.035 * np.sin(2.0 * np.pi * 4.2 * t) + 0.025 * lp_filter(rng.normal(0.0, 1.0, n), 18.0, 2)
    f_inst = base_f0 * drift

    # Synthesize jagged glottal impulse train with period-to-period chaos (subharmonic rasp + vocal fry!)
    glottal = np.zeros(n, dtype=np.float64)
    idx = 0
    pulse_num = 0
    while idx < n:
        f_now = float(np.clip(f_inst[idx], 70.0, 420.0))
        # Period-doubling bifurcation (alternating slightly long/short periods -> unmistakable monster scream rasp!)
        alt = 1.18 if (pulse_num % 2 == 0) else 0.84
        jitter = rng.uniform(0.86, 1.16)
        period = max(40, int((SR / f_now) * alt * jitter))
        amp = rng.uniform(0.55, 1.15) * (1.25 if (pulse_num % 2 == 0) else 0.72)
        # Sharp asymmetric glottal opening/closing pulse (~28 samples)
        plen = min(period, 42, n - idx)
        pt = np.linspace(0.0, 1.0, plen, endpoint=False)
        pulse = (np.sin(np.pi * pt) ** 1.4 - 0.55 * np.sin(2.0 * np.pi * pt)) * amp
        glottal[idx : idx + plen] += pulse
        idx += period
        pulse_num += 1

    # Add chaotic sub-40Hz throat-rattle modulation (makes breath noise rip and tear!)
    rattle_noise = lp_filter(rng.normal(0.0, 1.0, n), 55.0, order=2)
    rattle_mod = np.clip(0.58 + 0.65 * np.tanh(rattle_noise * 3.8), 0.12, 1.35)

    # Secondary upper-register false-fold screech (~430 Hz slightly lower than 470 Hz reference peak, heavily jittered!)
    screech_f = (432.0 - 48.0 * np.clip((t - 1.4) / 1.5, 0.0, 1.0)) * (1.0 + 0.075 * lp_filter(rng.normal(0.0, 1.0, n), 42.0, 2))
    screech_ph = np.cumsum(2.0 * np.pi * screech_f / SR)
    screech_cord = np.tanh((np.sin(screech_ph) + 0.5 * np.sin(2.0 * screech_ph + 0.5 * rattle_noise)) * 2.2) * (0.45 + 0.55 * rattle_mod)

    # Heavy turbulent breath / ripped-throat hiss excited by the glottal airflow
    breath = rng.normal(0.0, 1.0, n) * (0.55 + 0.75 * np.abs(glottal) + 0.45 * rattle_mod)
    source = glottal * 0.85 + screech_cord * 0.34 + breath * 0.78

    # 2. Time-varying monster throat formants (mouth opens wide at peak, narrows & drops on tail)
    mouth_open = np.clip(t / 0.24, 0.0, 1.0) * (1.0 - 0.28 * np.clip((t - 1.55) / 1.45, 0.0, 1.0))
    f1 = 365.0 + 95.0 * mouth_open   # ~440-460 Hz resonant roar core (just barely lower than 470-480 Hz!)
    f2 = 880.0 + 260.0 * mouth_open  # ~1080-1140 Hz hoarse throat bite
    f3 = 1620.0 + 420.0 * mouth_open # ~1950-2040 Hz piercing scream screech
    f4 = 2750.0 + 650.0 * mouth_open # ~3300 Hz raspy air edge

    c1 = biquad_bandpass_tv(source, f1, q=4.5) * 2.4
    c2 = biquad_bandpass_tv(source, f2, q=5.2) * 1.65
    c3 = biquad_bandpass_tv(source, f3, q=4.8) * 1.85
    c4 = biquad_bandpass_tv(breath, f4, q=3.2) * 0.95
    chest = bp_filter(glottal * 1.4 + breath * 0.3, 85.0, 185.0, order=2) * 1.35

    # 3. Dynamic dramatic envelope (initial snarling bark at 0.05s -> massive roaring eruption -> raspy fade)
    attack = np.clip(t / 0.11, 0.0, 1.0) ** 1.1
    bark_dip = 1.0 - 0.24 * np.exp(-((t - 0.22) ** 2) / 0.004)
    erupt = 0.72 + 0.28 * np.clip((t - 0.18) / 0.18, 0.0, 1.0)
    decay = np.where(t < 1.95, 1.0, np.exp(-((np.maximum(0.0, t - 1.95)) / 0.62) ** 1.35))
    tail_fade = np.clip((dur - t) / 0.22, 0.0, 1.0)
    env = attack * bark_dip * erupt * decay * tail_fade

    hi_roll = np.clip(1.0 - 0.55 * np.clip((t - 1.65) / 1.35, 0.0, 1.0), 0.45, 1.0)
    mix = (chest * 0.52 + c1 * 0.85 + c2 * 0.58 + c3 * 0.72 * hi_roll + c4 * 0.42 * hi_roll) * env

    # Warm analog-like soft clip + subtle asymmetric grit + outdoor night forest echo
    roar = np.tanh(mix * 2.1)
    roar = hp_filter(roar, 60.0, order=2)
    roar = forest_reverb(roar, wet=0.30)
    roar *= tail_fade
    write_wav("SpireStalker_Roar.wav", roar)


def build_spire_step():
    """0.55s heavy booming forest-floor spider footstep thud + dry twig/dirt crunch."""
    dur = 0.55
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(40912)

    # Deep earth thud (96 Hz -> 34 Hz heavy impact!)
    f_thud = 34.0 + 62.0 * np.exp(-t * 24.0)
    ph = np.cumsum(2.0 * np.pi * f_thud / SR)
    thud = np.tanh(np.sin(ph) * 2.3) * np.exp(-t * 9.5) * 0.95

    # Secondary weighty knock (145 Hz -> 68 Hz)
    f_mid = 68.0 + 78.0 * np.exp(-t * 32.0)
    mid_thump = np.sin(np.cumsum(2.0 * np.pi * f_mid / SR)) * np.exp(-t * 16.0) * 0.45

    # Forest floor grit, soil squish & sharp talon-claw stab
    noise = rng.normal(0.0, 1.0, n)
    dirt = bp_filter(noise, 280.0, 1100.0, order=2) * np.exp(-t * 14.0) * 0.36
    twig = bp_filter(noise, 1800.0, 4200.0, order=2) * np.exp(-((t - 0.018) ** 2) / 0.00025) * 0.38
    step = np.tanh((thud + mid_thump + dirt + twig) * 1.35)
    step *= np.clip((dur - t) / 0.06, 0.0, 1.0)
    write_wav("SpireStalker_Step.wav", step)


def build_spire_joint_creak():
    """0.85s eerie slow skeletal knuckle-crack & hollow woody arachnid click (zero bug squeak!)."""
    dur = 0.85
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(40913)

    sig = np.zeros(n, dtype=np.float64)
    # 3 staggered dry bone/wood joint snaps
    clicks = [(0.04, 1.0, 320.0), (0.21, 0.72, 265.0), (0.39, 0.85, 290.0)]
    for c_t, amp, f0 in clicks:
        dt = np.maximum(0.0, t - c_t)
        active = (t >= c_t).astype(np.float64)
        burst = rng.normal(0.0, 1.0, n) * np.exp(-dt * 75.0) * active
        woody = (
            bp_filter(burst, f0 * 0.8, f0 * 1.4, order=3) * 1.4
            + bp_filter(burst, f0 * 2.1, f0 * 3.4, order=3) * 0.9
            + bp_filter(burst, 1100.0, 2100.0, order=2) * 0.45
        )
        # Dry creak groan right before/after snap
        creak_f = f0 * 0.55 * (1.0 - 0.25 * np.exp(-dt * 12.0))
        creak = np.sin(np.cumsum(2.0 * np.pi * creak_f / SR)) * np.exp(-dt * 28.0) * active * 0.28
        sig += (woody + creak) * amp

    sig = forest_reverb(np.tanh(sig * 1.8), wet=0.28)
    sig *= np.clip((dur - t) / 0.08, 0.0, 1.0)
    write_wav("SpireStalker_JointCreak.wav", sig)


def build_spire_van_slam():
    """1.35s heavy frustrated monster slam against DeliveryVan metal hull."""
    dur = 1.35
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(40914)

    # Massive sub suspension shock
    f_sub = 42.0 + 75.0 * np.exp(-t * 18.0)
    sub = np.tanh(np.sin(np.cumsum(2.0 * np.pi * f_sub / SR)) * 2.6) * np.exp(-t * 4.8) * 0.90

    # Dissonant hollow sheet-metal van body clang (148, 287, 431, 712 Hz)
    metal = (
        0.50 * np.sin(2.0 * np.pi * 148.0 * t + 1.5 * np.exp(-t * 18.0)) * np.exp(-t * 5.2)
        + 0.42 * np.sin(2.0 * np.pi * 287.0 * t) * np.exp(-t * 6.8)
        + 0.34 * np.sin(2.0 * np.pi * 431.0 * t) * np.exp(-t * 8.4)
        + 0.24 * np.sin(2.0 * np.pi * 712.0 * t) * np.exp(-t * 11.0)
    )

    # Sharp metallic crunch & chassis rattle
    noise = rng.normal(0.0, 1.0, n)
    crunch = bp_filter(noise, 600.0, 3400.0, order=2) * np.exp(-t * 15.0) * 0.72
    rattle = bp_filter(noise, 190.0, 820.0, order=2) * (0.5 + 0.5 * np.sin(2.0 * np.pi * 26.0 * t)) * np.exp(-t * 4.2) * 0.32

    slam = np.tanh((sub + metal + crunch + rattle) * 1.45)
    slam = forest_reverb(slam, wet=0.22)
    slam *= np.clip((dur - t) / 0.12, 0.0, 1.0)
    write_wav("SpireStalker_VanSlam.wav", slam)


def build_spire_tree_leap():
    """1.85s explosive spider canopy vault: heavy launch thump + branch snaps + dense rustling leaves."""
    dur = 1.85
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(40915)

    # 1. Heavy spring-loaded launch push (0.0..0.28s)
    f_launch = 52.0 + 70.0 * np.exp(-t * 16.0)
    launch = np.tanh(np.sin(np.cumsum(2.0 * np.pi * f_launch / SR)) * 2.2) * np.exp(-t * 7.5) * 0.78

    # 2. Air whoosh upward (0.05..0.65s)
    noise = rng.normal(0.0, 1.0, n)
    whoosh_env = np.exp(-((t - 0.26) ** 2) / 0.045)
    whoosh = bp_filter(noise, 180.0, 950.0, order=2) * whoosh_env * 0.65

    # 3. Violent canopy branch cracks & thick foliage rustle (0.48..1.65s)
    snaps = np.zeros(n, dtype=np.float64)
    for st_t, amp in [(0.52, 0.95), (0.71, 0.72), (0.98, 0.58), (1.26, 0.42)]:
        dt = np.maximum(0.0, t - st_t)
        act = (t >= st_t).astype(np.float64)
        b = rng.normal(0.0, 1.0, n) * np.exp(-dt * 42.0) * act
        snaps += (bp_filter(b, 420.0, 2600.0, order=2) * 1.2 + bp_filter(b, 140.0, 420.0, order=2) * 0.7) * amp

    leaves_env = np.clip((t - 0.42) / 0.16, 0.0, 1.0) * np.exp(-np.maximum(0.0, t - 0.58) * 1.9)
    leaves = bp_filter(rng.normal(0.0, 1.0, n), 1200.0, 5600.0, order=2) * leaves_env * 0.58

    mix = np.tanh((launch + whoosh + snaps + leaves) * 1.35)
    mix = forest_reverb(mix, wet=0.30)
    mix *= np.clip((dur - t) / 0.15, 0.0, 1.0)
    write_wav("SpireStalker_TreeLeap.wav", mix)


if __name__ == "__main__":
    build_spire_roar()
    build_spire_step()
    build_spire_joint_creak()
    build_spire_van_slam()
    build_spire_tree_leap()
    print("ALL_5_SPIRE_SFX_DONE")
