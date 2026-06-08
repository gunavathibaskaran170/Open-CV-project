# Singularity Pull: 2D Gravitational Physics Sandbox 🌌

A real-time, interactive 2D physics sandbox game built from scratch using **Python, OpenCV, and NumPy**. This project was developed as a core hands-on milestone during my AI Internship, focusing on computer vision frames, real-time matrix rendering, and algorithmic physics simulation.

## 🎮 Game Concept & Mechanics

Unlike standard arcade titles where you control an object directly, **Singularity Pull** introduces an **indirect gravitational control mechanic**:

* **The Core:** You control a high-power, dense **Singularity Anchor Core** (Purple node with a black event horizon center) using your keyboard.
* **The Object:** A autonomous **Space Object** (Cyan node) drifts around the arena with basic inertia. 
* **The Physics:** Your Singularity Core exerts an invisible gravitational pull on the space object. The closer your core is to the object, the stronger the acceleration vector pulling it inward ($F \propto \frac{1}{d^2}$).
* **The Goal:** Maneuver your gravity well to curve, sling, and brake the space object's trajectory safely around moving obstacles to guide it into the green target portal!

---

## 🚀 Key Technical Features

* **Custom Vector Physics Engine:** Translates classical mechanics equations (inertia, space drag friction, and attraction vectors) directly into real-time coordinate modifications without relying on heavy third-party game engines.
* **Moving Obstacles & Real-time Collision Matrices:** Features dynamic "Anti-matter Pockets" (Red circles) that drift at randomized velocities and angles, bouncing perfectly off walls using trigonometric vectors.
* **Procedural Difficulty Scaling:** Features an infinite level progression model. Securing a stage increases the number of active obstacles, randomizes their sizes, and spikes their velocity coordinates.
* **Risk-Reward Scoring Layer:** Integrates a localized Euclidean distance algorithm tracking entity overlaps, rewarding a **+100 points bonus** for gathering a floating Gold Star before entering the finish gate.
* **Cross-Platform Input Mapping:** Developed using a robust 8-bit character mapping configuration mask (`W/A/S/D`) to ensure stable frame update ticks regardless of the host OS kernel layout.

---

## 🛠️ Tech Stack & Concepts Demonstrated

* **Language:** Python 3
* **Libraries:** `opencv-python`, `numpy`
* **Mathematical Applications:** Euclidean distance matrices, trigonometric vector distributions (`math.cos`/`math.sin`), non-linear physics force scaling.
* **Core Engineering Skills:** Real-time state machine management, multi-channel frame buffer rendering, dynamic asset instancing.

---

## 🕹️ Controls & Instructions

Before hitting the keys, ensure you **click inside the game graphics window** to focus the application:

| Key | Action |
| :---: | :--- |
| **W** | Move Gravitational Core **UP** |
| **S** | Move Gravitational Core **DOWN** |
| **A** | Move Gravitational Core **LEFT** |
| **D** | Move Gravitational Core **RIGHT** |
| **R** | **Restart / Next Level** (When Stage is Cleared or Crashed) |
| **ENTER** | **Advance** to the next randomized level |
| **Q** | **Quit** the game loop safely |

---

## 📦 How to Run the Application
**Clone the repository:**
   ```bash
   git clone [https://github.com/gunavathibaskaran170/Open-CV-project.git](https://github.com/gunavathibaskaran170/Open-CV-project.git)
   cd Open-CV-project
