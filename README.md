# 📸 3D-to-2D Pinhole Camera Model & Field of View (FoV) Projection

This repository demonstrates the mathematical foundation of computer vision by implementing a **Pinhole Camera Model** from scratch in Python. It simulates how 3D world coordinates are projected onto a 2D digital camera sensor, factoring in camera intrinsics, extrinsics, and Field of View (FoV) constraints.

### 🛠️ Core Concepts Implemented
* **Camera Intrinsics (K Matrix):** Modeling the internal camera parameters including focal length ($f$), pixel physical dimensions ($p_w, p_h$), and the principal point / optical center ($u_0, v_0$).
* **Extrinsic Parameters (R, t):** Applying 3D rigid body transformations (rotation matrices and translation vectors) to simulate the camera moving to different vantage points in the global coordinate frame.
* **Homogeneous Coordinates:** Utilizing matrix multiplication to project 3D space $(X, Y, Z)$ into 2D pixel space $(u, v)$.
* **Field of View (FoV) Validation:** Algorithmic verification to determine if the projected points fall within the physical constraints of the camera sensor's resolution (e.g., $1280 \times 960$).

### 📊 Simulation Results

**1. 3D World Frame & Camera Poses**
This visualization maps the global coordinate system. It shows the 3D trajectory of the target points and the spatial location of the camera at two different vantage points (Camera 1 and Camera 2).

![3D World Frame](3d_world.png)

**2. 2D Sensor Projection & FoV**
This simulates the actual digital sensor plane of the camera (1280x960 resolution). It projects the 3D points into 2D pixels, dynamically demonstrating how the camera's perspective changes when it moves from Position 1 to Position 2, while verifying that all features remain within the valid Field of View.

![2D Sensor Projection](2d_sensor.png)

### 🚀 How to Run
1. Ensure `numpy` and `matplotlib` are installed.
2. Run `camera_projection.py`.
3. The console will output the exact Intrinsic Matrix and the calculated $(u, v)$ pixel coordinates, while generating the 3D and 2D interactive plots.
