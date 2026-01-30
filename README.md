# unitree-h1-ros2
Using Unitree H1 with ROS2

## Installation

- ROS2 Jazzy

```bash
git submodule init

git submodule update

colcon build --symlink-install

source install/setup.bash
```

## Display Unitree H1 Robot in Rviz2

```bash
ros2 launch h1_description display.launch.py
```

![](docs/assests/unitree_h1_rviz.gif)
