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
        # Target width ~5.35 units, height ~1.55 units -> crystal-clear readability throughout the video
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

        # Equation 1: (1/2) m v^2 = (1 / 4πε0) * ((2e)(Ze) / d)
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

        # Equation 2: d = Z e^2 / (π ε0 m v^2)  ∝  1 / v^2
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

        # Compact scaling badge in top-right corner; title sits neatly centered-top beside the UL question box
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
        # ACT 1.5: Step-by-Step Solution (appears cleanly right after formula)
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

        # Cleanly fade out solution card to reveal the visual physics verification
        self.play(FadeOut(sol_box), FadeOut(sol_group), run_time=0.8)

        # ------------------------------------------------------------------
        # ACT 2: Synchronized Dual-Lane Physics Simulation + U(r) Curve
        # ------------------------------------------------------------------
        # Shifted neatly below the top-left Question Box so zero overlap occurs!
        x_start = -5.7
        x_nuc = 1.0
        y_lane1 = 0.52    # Top lane: initial speed v -> closest approach d
        y_lane2 = -1.55   # Bottom lane: initial speed v/2 -> closest approach 4d

        d1 = 0.72         # Distance d (scene units)
        d2 = 4.0 * d1     # Distance 4d = 2.88 (scene units)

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

        # U(r) vs r potential energy curve on the right side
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

        # Precompute real Coulomb trajectories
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

        # Phase A: Run until Case 1 hits closest approach d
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

        # Phase B: Continue until Case 2 hits closest approach 4d (while Case 1 rebounds)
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

        # Phase C: Let Case 2 rebound smoothly
        self.play(t_tracker.animate.set_value(t_sim), run_time=2.6, rate_func=linear)

        # Freeze particle updaters so we can cleanly rearrange all visual elements for the unified finale
        alpha1.clear_updaters()
        alpha2.clear_updaters()
        varr1.clear_updaters()
        varr2.clear_updaters()
        dot_g1.clear_updaters()
        dot_g2.clear_updaters()

        # ------------------------------------------------------------------
        # ACT 3: Unified Closing Dashboard — Everything Remains on Screen
        #   - Top-Left: Pinned Question Box (stays put)
        #   - Top-Center/Right: Title + d ∝ 1/v² Badge (stay put)
        #   - Mid-Left: Dual-Lane Simulation (d vs 4d) shifted slightly up & scaled cleanly
        #   - Mid-Right: U(r) ∝ 1/r Graph shifted slightly up-right & scaled cleanly
        #   - Bottom-Left: Step-by-Step Solution Card reappears cleanly
        #   - Bottom-Right: Final Boxed Result Card (v' = v/2 ⇒ K' = K/4 ⇒ d' = 4d)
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

        # Target compact Step-by-Step Solution card in bottom-left quadrant (x in [-6.75, +1.55], y in [-3.72, -1.25])
        sol_final = VGroup(sol_box, sol_group).copy()
        sol_final.scale_to_fit_height(2.38).to_corner(DL, buff=0.26)
        if sol_final.width > 8.4:
            sol_final.scale_to_fit_width(8.4).to_corner(DL, buff=0.26)

        # Final Answer Box in bottom-right quadrant (clean 2-line stacked takeaway beside solution card)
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

        # Smoothly lift & compact simulation + graph into the middle band, then bring back Step-by-Step Solution + Final Answer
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
        self.wait(2.2)

        # ------------------------------------------------------------------
        # ACT 4: Focused Finale — Solution & Final Answer Glide to Center,
        #        Everything Else Fades Out, Correct Option Appears in Middle,
        #        Fades Out Slowly, Then Pops Up 2 Times and Stays on Screen
        # ------------------------------------------------------------------
        fade_away = VGroup(
            q_card, title, law_badge, law_box,
            sim_group, graph_group,
        )

        # Smoothly clear screen while moving Solution (left-mid) & Final Answer (right-mid) to y = 0
        self.play(
            FadeOut(fade_away, run_time=1.1, rate_func=smooth),
            sol_final.animate.scale_to_fit_width(5.65).move_to([-3.88, 0.0, 0]),
            ans_card.animate.scale_to_fit_width(3.65).move_to([4.92, 0.0, 0]),
            run_time=1.35,
            rate_func=smooth,
        )
        self.wait(0.3)

        # Compute exact geometric midpoint between sol_final (left) and ans_card (right)
        mid_x = 0.5 * (sol_final.get_right()[0] + ans_card.get_left()[0])

        opt_kicker = Text("CORRECT OPTION", font="Segoe UI", font_size=16, weight=BOLD, color=COL_KE)
        opt_value = math_text("<b>4<i>d</i></b>", font_size=52, color=WHITE)
        opt_sub = Text("(4 times initial d)", font="Segoe UI", font_size=15, color=COL_MUTED)
        opt_content = VGroup(opt_kicker, opt_value, opt_sub).arrange(DOWN, buff=0.14)
        opt_glow = RoundedRectangle(
            width=opt_content.width + 0.72,
            height=opt_content.height + 0.58,
            corner_radius=0.18,
            color=COL_KE,
            stroke_width=3.2,
            fill_color="#064E3B",
            fill_opacity=0.22,
        )
        opt_box = RoundedRectangle(
            width=opt_content.width + 0.56,
            height=opt_content.height + 0.44,
            corner_radius=0.15,
            color=COL_KE,
            stroke_width=2.2,
            fill_color=COL_CARD,
            fill_opacity=0.96,
        )
        correct_badge = VGroup(opt_glow, opt_box, opt_content).move_to([mid_x, 0.0, 0])

        # 1) Appear once cleanly in the middle
        self.play(FadeIn(correct_badge, scale=0.84), run_time=0.85, rate_func=smooth)
        self.wait(0.6)

        # 2) Disappear slowly
        self.play(FadeOut(correct_badge), run_time=1.05, rate_func=smooth)
        self.wait(0.25)

        # 3) Pop up 1st time
        self.play(FadeIn(correct_badge, scale=0.86), run_time=0.45, rate_func=smooth)
        self.wait(0.45)
        self.play(FadeOut(correct_badge), run_time=0.45, rate_func=smooth)
        self.wait(0.2)

        # 4) Pop up 2nd time and stay on screen with a gentle elegant highlight
        self.play(FadeIn(correct_badge, scale=0.86), run_time=0.50, rate_func=smooth)
        self.play(Indicate(correct_badge, scale_factor=1.06, color=COL_KE), run_time=0.65)
        self.wait(1.6)

        # ------------------------------------------------------------------
        # ACT 5: Grand Full-Circle Finale — Unified Dashboard Returns with
        #        the Correct Option Card Centered Between the Two Bottom Cards
        # ------------------------------------------------------------------
        # Compute clean bottom-row target positions (total width = 6.2 + 2.55 + 3.85 = 12.60 inside 13.74)
        sol_bot = sol_final.copy().scale_to_fit_width(6.20).to_corner(DL, buff=0.24)
        ans_bot = ans_card.copy().scale_to_fit_height(sol_bot.height).to_corner(DR, buff=0.24)
        if ans_bot.width > 3.90:
            ans_bot.scale_to_fit_width(3.90).to_corner(DR, buff=0.24)
        bot_mid_x = 0.5 * (sol_bot.get_right()[0] + ans_bot.get_left()[0])
        bot_mid_y = sol_bot.get_center()[1]
        opt_bot = correct_badge.copy().scale_to_fit_height(sol_bot.height * 0.96).move_to([bot_mid_x, bot_mid_y, 0])
        max_opt_w = (ans_bot.get_left()[0] - sol_bot.get_right()[0]) - 0.32
        if opt_bot.width > max_opt_w:
            opt_bot.scale_to_fit_width(max_opt_w).move_to([bot_mid_x, bot_mid_y, 0])

        self.play(
            FadeIn(fade_away, run_time=1.25, rate_func=smooth),
            Transform(sol_final, sol_bot, run_time=1.25, rate_func=smooth),
            Transform(correct_badge, opt_bot, run_time=1.25, rate_func=smooth),
            Transform(ans_card, ans_bot, run_time=1.25, rate_func=smooth),
        )
        self.wait(2.8)
