# Rutherford Distance of Closest Approach — Manim CE Animation

A physically faithful **1080p60 Manim Community Edition** animation and step-by-step worked solution for head-on Rutherford scattering of an $\alpha$-particle toward a stationary heavy target nucleus ($+Ze$):

> **"An $\alpha$-particle directed head-on toward a stationary target nucleus with speed $v$ attains a distance of closest approach $d$. If its initial speed is reduced to half, what is the new distance of closest approach?"**

---

## Final Rendered Preview

![Final Unified Closing Frame](lastFraame_Screenshot%202026-12-25%20150722.png)

---

## Physics Summary

By conservation of mechanical energy, when an $\alpha$-particle (charge $+2e$, mass $m$) approaches a stationary heavy nucleus (charge $+Ze$) from infinity and momentarily stops at distance $d$:

$$\frac{1}{2} m v^2 = \frac{1}{4\pi\varepsilon_0} \frac{(2e)(Ze)}{d} \implies d = \frac{Z e^2}{\pi \varepsilon_0 m v^2} \propto \frac{1}{v^2}$$

When the initial speed is reduced to half ($v_2 = v/2$):
- Initial kinetic energy drops to one-fourth: $K_2 = \frac{1}{2}m(v/2)^2 = \frac{K}{4}$
- Ratio of closest approach distances:
  $$\frac{d_2}{d_1} = \left(\frac{v_1}{v_2}\right)^2 = \left(\frac{v}{v/2}\right)^2 = 2^2 = 4 \implies \mathbf{d_2 = 4d}$$

---

## Repository Contents

- [`alpha_closest_approach.py`](alpha_closest_approach.py) — Final Manim CE scene script (1080p60, zero-LaTeX Pango math, Velocity-Verlet ODE solver)
- [`media/videos/alpha_closest_approach/1080p60/AlphaClosestApproach.mp4`](media/videos/alpha_closest_approach/1080p60/AlphaClosestApproach.mp4) — Final rendered 1080p60 MP4 (~41s)
- [`requirements.txt`](requirements.txt) — Python dependencies (`manim>=0.22.0`, `numpy>=2.0.0`)
- [`README.md`](README.md) — Full physics notes, step-by-step script evolution log, and complete source code

---

## Quick Start & Re-Rendering

```powershell
python -m pip install -r requirements.txt
python -m manim -qh --media_dir media alpha_closest_approach.py AlphaClosestApproach
```

Quality flags: `-ql` (480p15 preview) • `-qm` (720p30) • `-qh` (1080p60) • `-qk` (4K60).

---

## Step-by-Step Script Evolution (From First Draft to Final Render)

This project was built iteratively across 6 conversation stages, with visual frame-by-frame QC after each render:

### Stage 1 — Initial Prototype (`MathTex` + Velocity-Verlet Physics)
- Built `simulate_head_on_coulomb()` using **Velocity-Verlet integration** of $\ddot{x} = -k/r^2$ ($k = \frac{1}{2}v_0^2 d_{\min}$) so both $\alpha$-particles decelerate smoothly under real $1/r^2$ Coulomb repulsion, stop momentarily at the exact turning points ($d$ and $4d$), and rebound with reversing velocity arrows.
- Paired the dual-lane simulation with a synchronized electrostatic potential curve $U(r) \propto 1/r$ showing tracking dots climbing to $K$ (at $d$) and $K/4$ (at $4d$).
- **Issue encountered**: Local MiKTeX was uninitialized, causing `MathTex` compilation to fail.

### Stage 2 — Zero-LaTeX Pango Math & `Cambria Math` Unicode Fix
- Replaced `MathTex` with two lightweight helpers (`math_text()` using Pango `MarkupText` and `math_frac()` drawing crisp horizontal fraction bars with `Line`), eliminating the LaTeX dependency completely and cutting render time significantly.
- **Visual QC catch**: Initial render with `Georgia` showed tofu boxes (`□`) for `∝` and `⟹`. Switched `math_text()` to **`Cambria Math`** and `⇒` (`U+21D2`), making every physics glyph (`α, π, ε₀, ∝, ⇒`) crisp and offline-ready.

### Stage 3 — Act 0: Line-by-Line Question Intro, 3D Y-Axis Rotation & Top-Left Dock
- Added **Act 0** before the formula derivation:
  - Question card fades in and reveals all 5 lines one by one.
  - Smooth 360° vertical-axis ($Y$) rotation swinging in and out of the screen via `Rotate(q_card, angle=TAU, axis=UP)`.
  - Smoothly glides and resizes (`scale_to_fit_width(5.35).to_corner(UL, buff=0.25)`) into a readable rectangular box pinned permanently in the top-left corner.
- **Visual QC catch**: `Case 1: v₀ = v` barely grazed the bottom border of the pinned Question Box. Shifted `y_lane1` to `0.52` and `lbl_case1` to `y_lane1 + 0.46` for generous breathing room.

### Stage 4 — Act 1.5: Step-by-Step Worked Solution + Raised Superscript Fix
- Inserted **Act 1.5** right after the energy conservation formula derivation, revealing a clean 4-step worked solution card (`Step 1 (Given)` → `Step 2 (Scaling Law)` → `Step 3 (Substitute)` → `Step 4 (Result): d₂ = 4d`) before transitioning into the visual simulation.
- **Visual QC catch**: `.arrange(RIGHT)` vertically re-centered the `2` exponents in `(v₁/v₂)²` and `(v/(v/2))²`. Fixed by grouping the closing parenthesis and exponent (`VGroup(rparen, exp2.next_to(rparen.get_corner(UR), RIGHT, buff=0.02))`) prior to `.arrange(RIGHT)`.

### Stage 5 — Act 3: Unified Closing Dashboard (Everything Simultaneously on Screen)
- Upgraded **Act 3** so the Step-by-Step Solution reappears at the end while **everything remains on screen**:
  - Cleared dynamic updaters after rebound, grouped `sim_group` and `graph_group`, and smoothly compacted them into the middle band (`sim_group.scale(0.74)` on mid-left, `graph_group.scale(0.78)` on mid-right).
  - Re-displayed the `Step-by-Step Solution` card in the bottom-left (`to_corner(DL, buff=0.26)`) paired with a matching-height `FINAL ANSWER` card (`v' = v / 2 ⇒ K' = K / 4` / `d' = 4d`) in the bottom-right (`to_corner(DR, buff=0.26)`).

### Stage 6 — Pacing Polish (Question Reveal Matched to Solution Speed)
- Slowed the Act 0 question line-by-line reveal from `run_time=0.55` (no pause) to `run_time=0.95` + `self.wait(0.45)` per line, matching the comfortable reading cadence of Act 1.5's Step-by-Step Solution.

---

## Complete Final Python Script (`alpha_closest_approach.py`)

```python
import numpy as np
from manim import *


def simulate_head_on_coulomb(x_start: float, x_nuc: float, v0: float, d_min: float, t_total: float, n_steps: int = 1200):
    """
    Velocity-Verlet integration of 1D repulsive Coulomb scattering toward a stationary nucleus at x = x_nuc.
    Particle starts at x_start (< x_nuc) moving in +x toward x_nuc.
    Repulsive potential U(r) = (1/2) * m * v0^2 * (d_min / r), where r = x_nuc - x.
    Turning point is strictly r = d_min.
    """
    r0 = x_nuc - x_start
    k = 0.5 * (v0 ** 2) * d_min  # a = -k / r^2
    v = v0 * np.sqrt(max(0.0, 1.0 - d_min / r0))
    x = x_start
    dt = t_total / n_steps

    xs = np.zeros(n_steps + 1)
    vs = np.zeros(n_steps + 1)

    for i in range(n_steps + 1):
        r = max(x_nuc - x, d_min * 0.98)
        xs[i] = x
        vs[i] = v
        if i < n_steps:
            a1 = -k / (r ** 2)
            x_new = x + v * dt + 0.5 * a1 * (dt ** 2)
            r_new = max(x_nuc - x_new, d_min * 0.98)
            a2 = -k / (r_new ** 2)
            v_new = v + 0.5 * (a1 + a2) * dt
            if x_new < x_start - 0.8:
                x_new = x_start - 0.8
                v_new = 0.0
            x, v = x_new, v_new

    ts = np.linspace(0.0, t_total, n_steps + 1)
    turn_idx = int(np.argmax(xs))
    return ts, xs, vs, turn_idx


def math_text(markup: str, font_size: int = 28, color=WHITE):
    return MarkupText(markup, font="Cambria Math", font_size=font_size, color=color)


def math_frac(num_markup: str, den_markup: str, font_size: int = 24, color=WHITE):
    num = math_text(num_markup, font_size=font_size, color=color)
    den = math_text(den_markup, font_size=font_size, color=color)
    w = max(num.width, den.width) + 0.16
    bar = Line(LEFT * w / 2, RIGHT * w / 2, color=color, stroke_width=2.0)
    return VGroup(num, bar, den).arrange(DOWN, buff=0.07)


class AlphaClosestApproach(Scene):
    def construct(self):
        self.camera.background_color = "#0F172A"

        COL_NUC = "#F59E0B"      # Amber gold for target nucleus (+Ze)
        COL_A1 = "#38BDF8"       # Electric cyan for Case 1 (speed v)
        COL_A2 = "#FB7185"       # Coral rose for Case 2 (speed v/2)
        COL_KE = "#34D399"       # Emerald for Kinetic Energy K
        COL_PE = "#FBBF24"       # Gold for Potential Energy U
        COL_MUTED = "#94A3B8"    # Slate muted text
        COL_CARD = "#1E293B"     # Dark slate card fill

        # ------------------------------------------------------------------
        # ACT 0: Question Appears Line-by-Line -> 3D Y-Axis Spin -> Dock UL
        # ------------------------------------------------------------------
        q_header = Text("QUESTION", font="Segoe UI", font_size=18, weight=BOLD, color=COL_A1)
        q_lines = VGroup(
            MarkupText("An α-particle directed head-on toward a", font="Segoe UI", font_size=26, color=WHITE),
            MarkupText("stationary target nucleus with speed <b><i>v</i></b> attains", font="Segoe UI", font_size=26, color=WHITE),
            MarkupText("a distance of closest approach <b><i>d</i></b>.", font="Segoe UI", font_size=26, color=WHITE),
            MarkupText("If its initial speed is reduced to half, what is", font="Segoe UI", font_size=26, color=COL_PE),
            MarkupText("the new distance of closest approach?", font="Segoe UI", font_size=26, color=COL_PE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)

        q_content = VGroup(q_header, q_lines).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(ORIGIN)
        q_box = RoundedRectangle(
            width=q_content.width + 0.75,
            height=q_content.height + 0.65,
            corner_radius=0.16,
            color=COL_A1,
            stroke_width=2.0,
            fill_color=COL_CARD,
            fill_opacity=0.95,
        ).move_to(q_content)

        # Reveal box, header, then question line by line (paced to match the solution speed)
        self.play(FadeIn(q_box, scale=0.96), FadeIn(q_header, shift=DOWN * 0.1), run_time=0.6)
        for line in q_lines:
            self.play(FadeIn(line, shift=RIGHT * 0.2), run_time=0.95)
            self.wait(0.45)
        self.wait(0.9)

        q_card = VGroup(q_box, q_content)

        # Smooth 3D rotation along vertical (Y) axis, in and out of the screen
        self.play(
            Rotate(q_card, angle=TAU, axis=UP, about_point=q_card.get_center()),
            run_time=1.8,
            rate_func=smooth,
        )
        self.wait(0.25)

        # Smoothly glide & resize into a readable rectangular box in the top-left corner
        self.play(
            q_card.animate.scale_to_fit_width(5.35).to_corner(UL, buff=0.25),
            run_time=1.1,
            rate_func=smooth,
        )
        self.wait(0.2)

        # ------------------------------------------------------------------
        # ACT 1: Title & Energy Conservation Derivation
        # ------------------------------------------------------------------
        title = Text("Distance of Closest Approach", font="Segoe UI", font_size=32, weight=BOLD, color=WHITE).move_to([2.6, 3.15, 0])
        subtitle = Text("Head-on Rutherford Scattering of an α-Particle", font="Segoe UI", font_size=18, color=COL_MUTED).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(title, shift=DOWN * 0.18), FadeIn(subtitle), run_time=0.8)

        eq1_lhs = VGroup(
            math_frac("1", "2", font_size=24, color=COL_KE),
            math_text("<i>m v</i><sup>2</sup>", font_size=30, color=COL_KE),
        ).arrange(RIGHT, buff=0.12)
        eq1_eq = math_text("=", font_size=30, color=WHITE)
        eq1_rhs = VGroup(
            math_frac("1", "4πε<sub>0</sub>", font_size=24, color=COL_PE),
            math_frac("(2<i>e</i>)(<i>Ze</i>)", "<i>d</i>", font_size=24, color=COL_PE),
        ).arrange(RIGHT, buff=0.16)
        eq1 = VGroup(eq1_lhs, eq1_eq, eq1_rhs).arrange(RIGHT, buff=0.22).move_to([0.3, 0.35, 0])

        eq2 = VGroup(
            math_text("<i>d</i>", font_size=32, color=COL_A1),
            math_text("=", font_size=30, color=WHITE),
            math_frac("<i>Z e</i><sup>2</sup>", "πε<sub>0</sub> <i>m v</i><sup>2</sup>", font_size=24, color=WHITE),
            math_text("∝", font_size=30, color=WHITE),
            math_frac("1", "<i>v</i><sup>2</sup>", font_size=24, color=COL_A2),
        ).arrange(RIGHT, buff=0.22).next_to(eq1, DOWN, buff=0.50)

        self.play(FadeIn(eq1, shift=UP * 0.15), run_time=1.1)
        self.wait(0.6)
        self.play(FadeIn(eq2, shift=UP * 0.15), run_time=1.1)
        self.wait(0.8)

        law_badge = VGroup(
            math_text("<i>d</i>  ∝", font_size=22, color=COL_PE),
            math_frac("1", "<i>v</i><sup>2</sup>", font_size=18, color=COL_PE),
        ).arrange(RIGHT, buff=0.12).to_corner(UR, buff=0.30)
        law_box = SurroundingRectangle(law_badge, color=COL_PE, buff=0.12, stroke_width=1.6, corner_radius=0.08)

        self.play(
            FadeOut(subtitle),
            FadeOut(eq1),
            ReplacementTransform(eq2, law_badge),
            Create(law_box),
            title.animate.scale(0.82).move_to([1.7, 3.28, 0]),
            run_time=1.0,
        )

        # ------------------------------------------------------------------
        # ACT 1.5: Step-by-Step Solution
        # ------------------------------------------------------------------
        sol_header = Text("Step-by-Step Solution", font="Segoe UI", font_size=24, weight=BOLD, color=COL_KE)

        step1 = VGroup(
            Text("Step 1 (Given):", font="Segoe UI", font_size=20, weight=BOLD, color=COL_A1),
            math_text("<i>v</i><sub>1</sub> = <i>v</i>  ⇒  <i>d</i><sub>1</sub> = <i>d</i>     and     <i>v</i><sub>2</sub> = <i>v</i> / 2  ⇒  <i>d</i><sub>2</sub> = ?", font_size=22, color=WHITE),
        ).arrange(RIGHT, buff=0.22)

        exp2_a = math_text("2", font_size=16, color=WHITE)
        rparen_a = math_text(")", font_size=36, color=WHITE)
        rparen_sq_a = VGroup(rparen_a, exp2_a.next_to(rparen_a.get_corner(UR), RIGHT, buff=0.02).shift(DOWN * 0.04))
        step2 = VGroup(
            Text("Step 2 (Scaling Law):", font="Segoe UI", font_size=20, weight=BOLD, color=COL_A1),
            math_frac("<i>d</i><sub>2</sub>", "<i>d</i><sub>1</sub>", font_size=20, color=WHITE),
            math_text("=", font_size=22, color=WHITE),
            math_text("(", font_size=36, color=WHITE),
            math_frac("<i>v</i><sub>1</sub>", "<i>v</i><sub>2</sub>", font_size=20, color=WHITE),
            rparen_sq_a,
        ).arrange(RIGHT, buff=0.14)

        exp2_b = math_text("2", font_size=16, color=WHITE)
        rparen_b = math_text(")", font_size=36, color=WHITE)
        rparen_sq_b = VGroup(rparen_b, exp2_b.next_to(rparen_b.get_corner(UR), RIGHT, buff=0.02).shift(DOWN * 0.04))
        step3 = VGroup(
            Text("Step 3 (Substitute):", font="Segoe UI", font_size=20, weight=BOLD, color=COL_A1),
            math_frac("<i>d</i><sub>2</sub>", "<i>d</i>", font_size=20, color=WHITE),
            math_text("=", font_size=22, color=WHITE),
            math_text("(", font_size=36, color=WHITE),
            math_frac("<i>v</i>", "<i>v</i> / 2", font_size=20, color=COL_PE),
            rparen_sq_b,
            math_text("=  2<sup>2</sup>  =  4", font_size=24, color=COL_PE),
        ).arrange(RIGHT, buff=0.14)

        step4 = VGroup(
            Text("Step 4 (Result):", font="Segoe UI", font_size=20, weight=BOLD, color=COL_A2),
            math_text("<b><i>d</i><sub>2</sub> = 4<i>d</i></b>", font_size=28, color=COL_A2),
            Text("(Closest approach becomes 4 times)", font="Segoe UI", font_size=19, color=COL_MUTED),
        ).arrange(RIGHT, buff=0.22)

        sol_group = VGroup(sol_header, step1, step2, step3, step4).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0.25, -0.82, 0])
        sol_box = RoundedRectangle(
            width=sol_group.width + 0.80,
            height=sol_group.height + 0.55,
            corner_radius=0.14,
            color="#334155",
            stroke_width=1.6,
            fill_color=COL_CARD,
            fill_opacity=0.92,
        ).move_to(sol_group)

        self.play(FadeIn(sol_box), FadeIn(sol_header, shift=DOWN * 0.1), run_time=0.6)
        for st in (step1, step2, step3, step4):
            self.play(FadeIn(st, shift=RIGHT * 0.2), run_time=0.95)
            self.wait(0.45)
        self.wait(1.1)

        self.play(FadeOut(sol_box), FadeOut(sol_group), run_time=0.8)

        # ------------------------------------------------------------------
        # ACT 2: Synchronized Dual-Lane Physics Simulation + U(r) Curve
        # ------------------------------------------------------------------
        x_start = -5.7
        x_nuc = 1.0
        y_lane1 = 0.52
        y_lane2 = -1.55

        d1 = 0.72
        d2 = 4.0 * d1

        axis1 = DashedLine([x_start - 0.3, y_lane1, 0], [x_nuc, y_lane1, 0], color="#334155", dash_length=0.12)
        axis2 = DashedLine([x_start - 0.3, y_lane2, 0], [x_nuc, y_lane2, 0], color="#334155", dash_length=0.12)

        def make_nucleus(y_pos):
            aura2 = Circle(radius=0.40, color=COL_NUC, fill_opacity=0.12, stroke_width=0).move_to([x_nuc, y_pos, 0])
            aura1 = Circle(radius=0.28, color=COL_NUC, fill_opacity=0.25, stroke_width=0).move_to([x_nuc, y_pos, 0])
            core = Circle(radius=0.20, color=COL_NUC, fill_opacity=1.0, stroke_width=1.5, stroke_color="#FEF3C7").move_to([x_nuc, y_pos, 0])
            lbl = math_text("<b>+<i>Ze</i></b>", font_size=14, color="#0F172A").move_to(core)
            return VGroup(aura2, aura1, core, lbl)

        nuc1 = make_nucleus(y_lane1)
        nuc2 = make_nucleus(y_lane2)

        lbl_case1 = math_text("Case 1:  <i>v</i><sub>0</sub> = <i>v</i>", font_size=21, color=COL_A1).move_to([-4.6, y_lane1 + 0.46, 0])
        lbl_case2 = math_text("Case 2:  <i>v</i><sub>0</sub> = <i>v</i> / 2", font_size=21, color=COL_A2).move_to([-4.5, y_lane2 + 0.46, 0])

        axes = Axes(
            x_range=[0.4, 4.2, 1],
            y_range=[0, 1.35, 0.5],
            x_length=3.9,
            y_length=3.1,
            axis_config={"color": "#64748B", "stroke_width": 1.6, "include_tip": True, "tip_length": 0.14},
        ).move_to([4.45, -0.30, 0])

        ax_x_lbl = math_text("<i>r</i>", font_size=19, color=COL_MUTED).next_to(axes.x_axis.get_end(), RIGHT, buff=0.08)
        ax_y_lbl = math_text("<i>U</i>(<i>r</i>)", font_size=19, color=COL_MUTED).next_to(axes.y_axis.get_end(), UP, buff=0.08)

        u_curve = axes.plot(lambda r: 0.72 / r, x_range=[0.56, 4.0], color=COL_PE, stroke_width=2.6)
        u_lbl = math_text("<i>U</i>(<i>r</i>) ∝ 1/<i>r</i>", font_size=18, color=COL_PE).move_to(axes.c2p(2.45, 1.18))

        e1_line = DashedLine(axes.c2p(0.4, 1.0), axes.c2p(4.0, 1.0), color=COL_A1, stroke_width=1.5, dash_length=0.08)
        e2_line = DashedLine(axes.c2p(0.4, 0.25), axes.c2p(4.0, 0.25), color=COL_A2, stroke_width=1.5, dash_length=0.08)
        e1_lbl = math_text("<i>K</i>", font_size=18, color=COL_A1).next_to(e1_line.get_right(), RIGHT, buff=0.08)
        e2_lbl = math_text("<i>K</i>/4", font_size=18, color=COL_A2).next_to(e2_line.get_right(), RIGHT, buff=0.08)

        self.play(
            Create(axis1), Create(axis2),
            FadeIn(nuc1), FadeIn(nuc2),
            FadeIn(lbl_case1), FadeIn(lbl_case2),
            Create(axes), FadeIn(ax_x_lbl), FadeIn(ax_y_lbl),
            Create(u_curve), FadeIn(u_lbl),
            Create(e1_line), Create(e2_line), FadeIn(e1_lbl), FadeIn(e2_lbl),
            run_time=1.2,
        )

        t_sim = 7.2
        ts1, xs1, vs1, turn1 = simulate_head_on_coulomb(x_start, x_nuc, v0=3.1, d_min=d1, t_total=t_sim)
        ts2, xs2, vs2, turn2 = simulate_head_on_coulomb(x_start, x_nuc, v0=1.55, d_min=d2, t_total=t_sim)

        t_tracker = ValueTracker(0.0)

        def interp(arr, t):
            return float(np.interp(t, ts1, arr))

        def make_alpha(col):
            halo = Circle(radius=0.22, color=col, fill_opacity=0.22, stroke_width=0)
            dot = Circle(radius=0.14, color=col, fill_opacity=1.0, stroke_width=1.2, stroke_color=WHITE)
            lbl = math_text("<b>α</b>", font_size=15, color="#0F172A").move_to(dot)
            return VGroup(halo, dot, lbl)

        alpha1 = make_alpha(COL_A1).move_to([x_start, y_lane1, 0])
        alpha2 = make_alpha(COL_A2).move_to([x_start, y_lane2, 0])

        alpha1.add_updater(lambda m: m.move_to([interp(xs1, t_tracker.get_value()), y_lane1, 0]))
        alpha2.add_updater(lambda m: m.move_to([interp(xs2, t_tracker.get_value()), y_lane2, 0]))

        def make_vel_arrow(xs_arr, vs_arr, y_pos, col, v_scale=0.34):
            def _build():
                t = t_tracker.get_value()
                x = interp(xs_arr, t)
                v = interp(vs_arr, t)
                if abs(v) < 0.08:
                    return VGroup()
                dx = v * v_scale
                start = np.array([x + (0.17 if dx > 0 else -0.17), y_pos, 0])
                end = start + np.array([dx, 0, 0])
                return Arrow(start, end, buff=0, stroke_width=3.0, max_tip_length_to_length_ratio=0.32, color=col)
            return always_redraw(_build)

        varr1 = make_vel_arrow(xs1, vs1, y_lane1, COL_A1)
        varr2 = make_vel_arrow(xs2, vs2, y_lane2, COL_A2)

        dot_g1 = always_redraw(lambda: Dot(
            axes.c2p(min(4.0, max(0.56, x_nuc - interp(xs1, t_tracker.get_value()))),
                     min(1.3, 0.72 / max(0.56, x_nuc - interp(xs1, t_tracker.get_value())))),
            radius=0.075, color=COL_A1, stroke_width=1.5, stroke_color=WHITE
        ))
        dot_g2 = always_redraw(lambda: Dot(
            axes.c2p(min(4.0, max(0.56, x_nuc - interp(xs2, t_tracker.get_value()))),
                     min(1.3, 0.72 / max(0.56, x_nuc - interp(xs2, t_tracker.get_value())))),
            radius=0.075, color=COL_A2, stroke_width=1.5, stroke_color=WHITE
        ))

        self.add(alpha1, alpha2, varr1, varr2, dot_g1, dot_g2)

        t_turn1 = float(ts1[turn1])
        self.play(t_tracker.animate.set_value(t_turn1), run_time=3.2, rate_func=linear)

        x_t1 = x_nuc - d1
        mark1 = DashedLine([x_t1, y_lane1 - 0.38, 0], [x_t1, y_lane1 + 0.38, 0], color=COL_A1, stroke_width=2.0)
        dim1 = DoubleArrow([x_t1, y_lane1 - 0.46, 0], [x_nuc, y_lane1 - 0.46, 0], buff=0, stroke_width=2.0, tip_length=0.14, color=COL_A1)
        dim1_lbl = math_text("<b><i>d</i></b>", font_size=22, color=COL_A1).next_to(dim1, DOWN, buff=0.06)
        g_drop1 = DashedLine(axes.c2p(d1, 1.0), axes.c2p(d1, 0), color=COL_A1, stroke_width=1.5)
        g_lbl1 = math_text("<i>d</i>", font_size=18, color=COL_A1).next_to(axes.c2p(d1, 0), DOWN, buff=0.10)

        self.play(
            Create(mark1), Create(dim1), FadeIn(dim1_lbl),
            Create(g_drop1), FadeIn(g_lbl1),
            run_time=0.8,
        )

        t_turn2 = float(ts2[turn2])
        self.play(t_tracker.animate.set_value(t_turn2), run_time=2.6, rate_func=linear)

        x_t2 = x_nuc - d2
        mark2 = DashedLine([x_t2, y_lane2 - 0.38, 0], [x_t2, y_lane2 + 0.38, 0], color=COL_A2, stroke_width=2.0)
        dim2 = DoubleArrow([x_t2, y_lane2 - 0.46, 0], [x_nuc, y_lane2 - 0.46, 0], buff=0, stroke_width=2.0, tip_length=0.14, color=COL_A2)
        dim2_lbl = math_text("<b>4<i>d</i></b>", font_size=22, color=COL_A2).next_to(dim2, DOWN, buff=0.06)
        g_drop2 = DashedLine(axes.c2p(d2, 0.25), axes.c2p(d2, 0), color=COL_A2, stroke_width=1.5)
        g_lbl2 = math_text("4<i>d</i>", font_size=18, color=COL_A2).next_to(axes.c2p(d2, 0), DOWN, buff=0.10)

        self.play(
            Create(mark2), Create(dim2), FadeIn(dim2_lbl),
            Create(g_drop2), FadeIn(g_lbl2),
            run_time=0.8,
        )

        self.play(t_tracker.animate.set_value(t_sim), run_time=2.6, rate_func=linear)

        alpha1.clear_updaters()
        alpha2.clear_updaters()
        varr1.clear_updaters()
        varr2.clear_updaters()
        dot_g1.clear_updaters()
        dot_g2.clear_updaters()

        # ------------------------------------------------------------------
        # ACT 3: Unified Closing Dashboard — Everything Remains on Screen
        # ------------------------------------------------------------------
        sim_group = VGroup(
            axis1, axis2, nuc1, nuc2, lbl_case1, lbl_case2,
            alpha1, alpha2, varr1, varr2,
            mark1, dim1, dim1_lbl, mark2, dim2, dim2_lbl,
        )
        graph_group = VGroup(
            axes, ax_x_lbl, ax_y_lbl, u_curve, u_lbl,
            e1_line, e2_line, e1_lbl, e2_lbl,
            dot_g1, dot_g2, g_drop1, g_lbl1, g_drop2, g_lbl2,
        )

        sol_final = VGroup(sol_box, sol_group).copy()
        sol_final.scale_to_fit_height(2.38).to_corner(DL, buff=0.26)
        if sol_final.width > 8.4:
            sol_final.scale_to_fit_width(8.4).to_corner(DL, buff=0.26)

        ans_title = Text("FINAL ANSWER", font="Segoe UI", font_size=16, weight=BOLD, color=COL_A2)
        ans_line1 = math_text("<i>v</i>' = <i>v</i> / 2   ⇒   <i>K</i>' = <i>K</i> / 4", font_size=22, color=WHITE)
        ans_line2 = math_text("<b><i>d</i>' = 4<i>d</i></b>", font_size=34, color=COL_A2)
        ans_content = VGroup(ans_title, ans_line1, ans_line2).arrange(DOWN, buff=0.16)
        ans_box = RoundedRectangle(
            width=max(ans_content.width + 0.65, 4.65),
            height=sol_final.height,
            corner_radius=0.14,
            color=COL_A2,
            stroke_width=2.0,
            fill_color=COL_CARD,
            fill_opacity=0.95,
        )
        ans_content.move_to(ans_box.get_center())
        ans_card = VGroup(ans_box, ans_content).to_corner(DR, buff=0.26)

        self.play(
            sim_group.animate.scale(0.74).move_to([-2.75, 0.28, 0]),
            graph_group.animate.scale(0.78).move_to([4.40, 0.62, 0]),
            run_time=1.0,
            rate_func=smooth,
        )
        self.play(
            FadeIn(sol_final, shift=UP * 0.18),
            FadeIn(ans_card, shift=UP * 0.18),
            run_time=1.1,
        )
        self.wait(3.0)
```

---

## Voiceover Script (~41 Seconds — Synced to `AlphaClosestApproach.mp4`)

Read at a calm, steady classroom pace (~130–140 WPM). Each timestamp matches the exact visual cue in the rendered 1080p60 video.

| Timestamp | Visual On Screen | Voiceover Line |
| :--- | :--- | :--- |
| **0:00 – 0:08** | Question appears line by line inside the card | *"Let's solve a classic Class 12 Physics problem: an alpha particle is fired head-on toward a stationary target nucleus with speed $v$, and reaches a distance of closest approach $d$. If we cut its initial speed in half, what happens to the new distance of closest approach?"* |
| **0:08 – 0:11** | Question card spins 360° and docks in the top-left corner | *"Let's pin the question in the corner and break down the physics."* |
| **0:11 – 0:16** | Energy conservation formula & $d \propto 1/v^2$ derivation | *"At the turning point, the alpha particle momentarily stops—so all of its initial kinetic energy, $\frac{1}{2}mv^2$, converts completely into electrostatic potential energy, $\frac{1}{4\pi\varepsilon_0}\frac{(2e)(Ze)}{d}$. Rearranging for $d$ gives the key relationship: distance of closest approach is inversely proportional to $v^2$."* |
| **0:16 – 0:23** | Step-by-Step Solution card (Steps 1 to 4) | *"Now plug in the numbers. Initially, speed $v$ gives distance $d$. Since $d$ scales as $1/v^2$, the ratio $d_2$ over $d_1$ equals $(v_1/v_2)^2$. Substituting $v_2 = v/2$, the ratio becomes $2^2$, which is $4$. So the new distance of closest approach is $4d$—four times farther out."* |
| **0:23 – 0:34** | Dual-lane Coulomb simulation ($v$ vs $v/2$) + live $U(r) \propto 1/r$ curve | *"Watch what this looks like in real time. Both particles feel the exact same $1/r^2$ Coulomb repulsion. The cyan particle at speed $v$ climbs all the way up the $U(r)$ curve to energy $K$ and turns around at distance $d$. The coral particle at half the speed carries only one-fourth the kinetic energy, $K/4$, so it hits the potential barrier much earlier—turning around cleanly at $4d$."* |
| **0:34 – 0:41** | Unified closing dashboard (Question + Simulation + Graph + Solution + Final Answer) | *"So remember the rule: halving the speed cuts kinetic energy to one-fourth, which pushes the distance of closest approach out to $4d$."* |

