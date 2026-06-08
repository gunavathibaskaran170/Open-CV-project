import cv2
import numpy as np
import random
import math

# Window Configuration Setup
WIDTH, HEIGHT = 600, 600

# Universal Physics Constants
GRAVITY_STRENGTH = 45.0  # Force scale factor of gravity pull
MAX_GRAVITY_DIST = 300.0  # Distance cap for force drop-off tracking
DRAG = 0.995             # Kinetic space drag friction matching inertia

# Entity Settings
obj_radius = 8
core_radius = 14
CORE_SPEED = 12
goal_radius = 25
star_radius = 10

# Game Progression Tracking
current_level = 1
total_score = 0
star_collected = False

def generate_level(level_number):
    """Generates dynamic layouts that scale in difficulty based on the current level"""
    global star_collected
    star_collected = False
    
    # 1. Randomize Portal/Goal Location
    g_x = random.randint(100, WIDTH - 100)
    g_y = random.randint(100, HEIGHT - 100)
    
    # 2. Randomize Moving Space Object Location
    o_x = random.randint(50, WIDTH - 50)
    o_y = random.randint(50, HEIGHT - 50)
    while math.hypot(o_x - g_x, o_y - g_y) < 150:
        o_x = random.randint(50, WIDTH - 50)
        o_y = random.randint(50, HEIGHT - 50)
    
    o_vel = [random.uniform(-2.0, 2.0), random.uniform(-2.0, 2.0)]
    
    # 3. Randomize Player Gravity Core Location
    c_x = random.randint(100, WIDTH - 100)
    c_y = random.randint(100, HEIGHT - 100)

    # 4. Spawn Bonus Star (Keep it away from immediate start positions)
    s_x = random.randint(100, WIDTH - 100)
    s_y = random.randint(100, HEIGHT - 100)
    while math.hypot(s_x - o_x, s_y - o_y) < 100:
        s_x = random.randint(100, WIDTH - 100)
        s_y = random.randint(100, HEIGHT - 100)
    star_position = (s_x, s_y)

    # 5. Scaling Obstacles: Number of hazards increases with levels (Max 6)
    moving_hazards = []
    num_hazards = min(2 + level_number, 6)
    
    # Hazard speeds scale up as levels progress
    max_speed = 1.5 + (level_number * 0.4)
    
    for _ in range(num_hazards):
        h_radius = random.randint(15, 30)
        h_x = random.randint(100, WIDTH - 100)
        h_y = random.randint(100, HEIGHT - 100)
        
        # Avoid instant spawning overlap crashes
        while math.hypot(h_x - o_x, h_y - o_y) < 70 or math.hypot(h_x - c_x, h_y - c_y) < 70:
            h_x = random.randint(100, WIDTH - 100)
            h_y = random.randint(100, HEIGHT - 100)
            
        speed = random.uniform(1.0, max_speed)
        angle = random.uniform(0, 2 * math.pi)
        h_vx = speed * math.cos(angle)
        h_vy = speed * math.sin(angle)
        
        moving_hazards.append({
            "pos": [float(h_x), float(h_y)],
            "vel": [h_vx, h_vy],
            "radius": h_radius
        })
        
    return [o_x, o_y], o_vel, [c_x, c_y], (g_x, g_y), star_position, moving_hazards

# Setup first level
obj_pos, obj_vel, core_pos, goal_pos, star_pos, hazards = generate_level(current_level)

# State Control Flags
game_over = False
level_cleared = False
status_text = f"LEVEL {current_level}: Collect the Gold Star for +100 bonus points!"

cv2.namedWindow("Singularity Pull: Multi-Level Sandbox")

while True:
    # 1. Structural Matrix Canvas Layout
    game_window = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    game_window[:, :] = (18, 8, 8) # Space background

    # 2. Render Static Objects & Goals
    # Draw Goal Portal
    cv2.circle(game_window, goal_pos, goal_radius, (0, 255, 0), 2, cv2.LINE_AA)
    cv2.circle(game_window, goal_pos, int(goal_radius * 0.6), (0, 140, 0), -1)
    
    # Draw Gold Bonus Star (if not collected yet)
    if not star_collected:
        cv2.circle(game_window, star_pos, star_radius, (0, 215, 255), -1, cv2.LINE_AA) # Gold fill
        cv2.circle(game_window, star_pos, star_radius + 3, (0, 255, 255), 1, cv2.LINE_AA)
        cv2.putText(game_window, "BONUS", (star_pos[0] - 22, star_pos[1] - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 255, 255), 1)

    # Update and Render Moving Obstacles
    for hazard in hazards:
        if not game_over and not level_cleared:
            hazard["pos"][0] += hazard["vel"][0]
            hazard["pos"][1] += hazard["vel"][1]
            
            # Boundary bouncing logic
            if hazard["pos"][0] <= hazard["radius"] or hazard["pos"][0] >= WIDTH - hazard["radius"]:
                hazard["vel"][0] *= -1
                hazard["pos"][0] = max(hazard["radius"], min(WIDTH - hazard["radius"], hazard["pos"][0]))
            if hazard["pos"][1] <= hazard["radius"] or hazard["pos"][1] >= HEIGHT - hazard["radius"]:
                hazard["vel"][1] *= -1
                hazard["pos"][1] = max(hazard["radius"], min(HEIGHT - hazard["radius"], hazard["pos"][1]))

        # Render Hazard Units
        h_center = (int(hazard["pos"][0]), int(hazard["pos"][1]))
        cv2.circle(game_window, h_center, hazard["radius"], (0, 0, 160), -1)
        cv2.circle(game_window, h_center, hazard["radius"] + 4, (0, 0, 255), 1, cv2.LINE_AA)

    # 3. Physics Processing Calculation Loop
    if not game_over and not level_cleared:
        dx = core_pos[0] - obj_pos[0]
        dy = core_pos[1] - obj_pos[1]
        distance = math.hypot(dx, dy)

        if 0.1 < distance < MAX_GRAVITY_DIST:
            force = GRAVITY_STRENGTH / (max(22.0, distance) ** 1.15)
            obj_vel[0] += (dx / distance) * force
            obj_vel[1] += (dy / distance) * force

            # Draw gravitational link laser line string connection
            pulse_alpha = int(255 * (1.0 - (distance / MAX_GRAVITY_DIST)))
            cv2.line(game_window, (int(obj_pos[0]), int(obj_pos[1])), (core_pos[0], core_pos[1]), (pulse_alpha, 0, pulse_alpha), 1, cv2.LINE_AA)

        # Update position coordinates vectors
        obj_vel[0] *= DRAG
        obj_vel[1] *= DRAG
        obj_pos[0] += obj_vel[0]
        obj_pos[1] += obj_vel[1]

        # Border Wall Collisions
        if obj_pos[0] <= obj_radius or obj_pos[0] >= WIDTH - obj_radius:
            obj_vel[0] *= -1.0
            obj_pos[0] = max(obj_radius, min(WIDTH - obj_radius, obj_pos[0]))
        if obj_pos[1] <= obj_radius or obj_pos[1] >= HEIGHT - obj_radius:
            obj_vel[1] *= -1.0
            obj_pos[1] = max(obj_radius, min(HEIGHT - obj_radius, obj_pos[1]))

        # 4. Check Intersections Game State Conditions
        # Check Bonus Star pickup collision
        if not star_collected:
            if math.hypot(obj_pos[0] - star_pos[0], obj_pos[1] - star_pos[1]) < (obj_radius + star_radius):
                star_collected = True
                total_score += 100
                status_text = "BONUS! +100 Points collected! Now enter the portal."

        # Check Hazard Collisions
        for hazard in hazards:
            if math.hypot(obj_pos[0] - hazard["pos"][0], obj_pos[1] - hazard["pos"][1]) < (obj_radius + hazard["radius"]):
                game_over = True
                status_text = f"CRASHED! Lost at Level {current_level}."

        # Check Goal Portal Entrance Collision
        if math.hypot(obj_pos[0] - goal_pos[0], obj_pos[1] - goal_pos[1]) < goal_radius:
            level_cleared = True
            total_score += 50  # Base level clear points
            status_text = f"LEVEL {current_level} CLEAR! +50 Points awarded."

    # 5. Core Entities Rendering Diagrams
    # Draw Moving Target Ball
    cv2.circle(game_window, (int(obj_pos[0]), int(obj_pos[1])), obj_radius, (255, 255, 0), -1, cv2.LINE_AA)
    
    # Draw Gravity Center core
    cv2.circle(game_window, (core_pos[0], core_pos[1]), 14, (160, 0, 160), -1, cv2.LINE_AA)
    cv2.circle(game_window, (core_pos[0], core_pos[1]), 6, (0, 0, 0), -1)

    # Headboard UI panel status tracking string values
    cv2.putText(game_window, f"SCORE: {total_score}", (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(game_window, f"LEVEL: {current_level}", (WIDTH - 110, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2, cv2.LINE_AA)
    cv2.putText(game_window, status_text, (15, HEIGHT - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1, cv2.LINE_AA)
    
    if game_over:
        cv2.putText(game_window, "GAME OVER", (WIDTH // 2 - 100, HEIGHT // 2), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2, cv2.LINE_AA)
        cv2.putText(game_window, "Press 'R' to Restart from Level 1", (WIDTH // 2 - 145, HEIGHT // 2 + 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1, cv2.LINE_AA)
    elif level_cleared:
        cv2.putText(game_window, "STAGE SECURED!", (WIDTH // 2 - 120, HEIGHT // 2), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)
        cv2.putText(game_window, "Press 'ENTER' to Advance Next Level", (WIDTH // 2 - 150, HEIGHT // 2 + 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

    cv2.imshow("Singularity Pull: Multi-Level Sandbox", game_window)

    # 6. Keyboard Controller Inputs Map Event Ticks
    key = cv2.waitKey(25) & 0xFF
    
    if key == ord('q'):
        break
    
    # Enter key behavior matrix setup (ASCII code 13) to advance next stage maps
    elif key == 13 and level_cleared:
        current_level += 1
        obj_pos, obj_vel, core_pos, goal_pos, star_pos, hazards = generate_level(current_level)
        level_cleared = False
        status_text = f"Entering Level {current_level}! Speed vectors increased."
        continue
        
    elif key == ord('r') and game_over:
        # Hard reset back to initial base metrics configurations
        current_level = 1
        total_score = 0
        obj_pos, obj_vel, core_pos, goal_pos, star_pos, hazards = generate_level(current_level)
        game_over = False
        level_cleared = False
        status_text = "System completely rebooted back to Level 1!"
        continue

    # Active Movement Logic Triggers Matrix updates
    if not game_over and not level_cleared:
        if key == ord('w'):
            core_pos[1] = max(15, core_pos[1] - CORE_SPEED)
        elif key == ord('s'):
            core_pos[1] = min(HEIGHT - 15, core_pos[1] + CORE_SPEED)
        elif key == ord('a'):
            core_pos[0] = max(15, core_pos[0] - CORE_SPEED)
        elif key == ord('d'):
            core_pos[0] = min(WIDTH - 15, core_pos[0] + CORE_SPEED)

cv2.destroyAllWindows()