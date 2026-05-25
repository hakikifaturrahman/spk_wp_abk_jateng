# Design System Strategy: The Analytical Sentinel

## 1. Overview & Creative North Star
This design system is built for the **Analytical Sentinel**. In the context of a Decision Support System (DSS) using the Weighted Product (WP) method, the UI must do more than display data—it must project authority, precision, and calculated depth. 

The "Analytical Sentinel" moves away from the "flat dashboard" trope. Instead, it adopts a **High-End Editorial** aesthetic. We achieve this through **Intentional Asymmetry** (placing heavy data visualizations off-center to drive focus), **Tonal Layering** (using light to define space rather than lines), and a **Dramatic Type Scale**. The goal is to make the administrator feel they are interacting with a high-fidelity instrument, not just a spreadsheet.

---

## 2. Colors & Surface Architecture
The palette is rooted in a deep, nocturnal foundation. The interplay between the neutral surfaces and the vibrant Risk Palette creates a functional hierarchy where data "pops" against a void.

### The "No-Line" Rule
Standard dashboards rely on 1px borders to separate content. **This design system prohibits 1px solid borders for sectioning.** 
Boundaries must be defined by:
- **Background Shifts:** Placing a `surface_container_low` (#1A1C20) card against the `surface` (#111317) background.
- **Tonal Transitions:** Using subtle shifts in luminance to imply the edge of a container.

### Surface Hierarchy & Nesting
Treat the UI as a physical stack of materials. 
- **Base Level:** `surface` (#111317) is the floor.
- **Structural Sections:** `surface_container` (#1E2024) defines large functional areas.
- **Active Cards:** `surface_container_high` (#282A2E) or `highest` (#333539) are used for the most interactive elements to provide a natural "lift."

### The "Glass & Gradient" Rule
To elevate the DSS beyond a basic utility, use **Glassmorphism** for floating overlays (e.g., filter panels or detail modals). Use `surface_variant` (#333539) at 60% opacity with a 20px backdrop blur. 
**Signature Texture:** For primary CTAs and Decision Score highlights, apply a subtle linear gradient from `primary` (#78DC77) to `primary_container` (#4CAF50) at a 135-degree angle. This adds a "lithic" soul to the interface.

---

## 3. Typography: Editorial Authority
We use **Inter** not as a default, but as a Swiss-style precision tool.

- **The Power Gap:** Use a high contrast between `display-lg` (3.5rem) for primary WP scores and `label-sm` (0.6875rem) for technical metadata. This creates an editorial rhythm that guides the eye to the most critical decision points first.
- **Headlines:** `headline-lg` (2rem) should be used sparingly for page titles with a `-0.02em` letter-spacing to feel "ink-heavy" and premium.
- **Data Labels:** All `label-md` and `label-sm` elements should be in uppercase with a `+0.05em` letter-spacing to ensure maximum readability in high-density data tables.

---

## 4. Elevation & Depth
In this system, depth is a functional tool for decision-making, not just an ornament.

- **The Layering Principle:** Avoid shadows for static cards. Instead, nest `surface_container_lowest` (#0C0E12) elements inside `surface_container` (#1E2024) to create "wells" for data input, or stack `surface_container_high` (#282A2E) on top to create "islands" of information.
- **Ambient Shadows:** For floating elements (Modals, Tooltips), use a shadow color derived from `on_surface` at 6% opacity with a 32px blur and 16px Y-offset. It should feel like a soft glow of dark light.
- **The Ghost Border Fallback:** If a divider is strictly necessary for accessibility, use the "Ghost Border": `outline_variant` (#3F4A3C) at **15% opacity**. It should be felt, not seen.

---

## 5. Components & Administrative Utility

### Decision Metrics (Risk Palette)
The Risk Palette must be used with semantic intent. These are not just colors; they are "Status Lights":
- **Safe (#4CAF50):** Used for WP scores in the top 10th percentile.
- **Very High Risk (#FFCDD2):** Used as a flood-fill background for critical alerts to demand immediate redirection of attention.

### Buttons & Interaction
- **Primary:** Gradient-filled (#78DC77 to #4CAF50), no border, `md` (0.375rem) roundedness.
- **Secondary:** Surface-colored with a `Ghost Border`. On hover, the opacity of the ghost border increases to 40%.
- **Weighted Input Fields:** Use `surface_container_lowest` (#0C0E12) for the field background to create a "recessed" look. The focus state should be a 1px `primary` (#78DC77) bottom-border only.

### Cards & Lists
**Forbid the use of divider lines.** To separate candidates in a WP ranking list:
1. Use a 12px vertical gap (from the spacing scale).
2. Alternate background colors slightly between `surface_container` and `surface_container_low`.
3. Use a `primary` color vertical accent bar (2px wide) only for the "Top Ranked" item.

### Specialized DSS Components
- **The Weighted Matrix:** Use a "Glass" header for the matrix to allow the underlying data rows to scroll beneath it, maintaining context without visual clutter.
- **The Sensitivity Slider:** A custom slider using `primary` for the track and a `surface_bright` (#37393D) thumb with a heavy ambient shadow.

---

## 6. Do's and Don'ts

### Do:
- **Embrace Negative Space:** Allow at least 48px of padding between major logical blocks. Let the data breathe.
- **Use Intentional Asymmetry:** If a WP calculation has 5 variables, don't force them into a 3x2 grid. Use a 3+2 layout with varying card widths to create visual interest.
- **Subtle Motion:** Use 200ms ease-in-out transitions for hover states on data rows.

### Don't:
- **Don't use pure white (#FFFFFF):** It is too jarring in a dark editorial theme. Use `on_surface` (#E2E2E7) for maximum legibility.
- **Don't use 100% opaque borders:** They break the "frosted" high-end feel and create "visual noise" that distracts from the decision-making process.
- **Don't use generic icons:** Ensure all iconography is "stroke-based" and uses the `outline` (#899484) token weight.