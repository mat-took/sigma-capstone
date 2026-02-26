"""Rotating Dice, by Matheus Soffiati
Rotating animations for 3d RPG dice shapes.
Less cool version at https://nostarch.com/big-book-small-python-projects
AI only used to properly document functions (thinking shown in Rotating_hell.ipynb)
"""

import math
import time
import sys
import os
import rich

# Set constants. Check rotate() to understand how they're used.

text_colour = "bold red"
pause_amount = 0.1
x_rotation_speed = 0.03
y_rotation_speed = 0.08
z_rotation_speed = 0.13

# (!) Do not change below

rotate_speed = [x_rotation_speed, y_rotation_speed, z_rotation_speed]
screen_width = 80
screen_height = 24
PHI = (1 + math.sqrt(5)) / 2  # Golden ratio for building shapes
# Thank you Claude for dice_dict. Links the number of sides of a shape to it's corner positions and edge index mappings.
dice_dict = {
    '4': {
        'name': 'tetrahedron',
        'corners': [
            [1,  1,  1],  # Point 0
            [1, -1, -1],  # Point 1
            [-1,  1, -1],  # Point 2
            [-1, -1,  1]   # Point 3
        ],
        'edges': [
            (0, 1), (0, 2), (0, 3),  # Edges from vertex 0
            (1, 2), (1, 3),          # Edges from vertex 1
            (2, 3)                   # Edge from vertex 2
        ]
    },

    '6': {
        'name': 'cube',
        'corners': [
            [-1, -1, -1],  # Point 0
            [1, -1, -1],  # Point 1
            [-1, -1,  1],  # Point 2
            [1, -1,  1],  # Point 3
            [-1,  1, -1],  # Point 4
            [1,  1, -1],  # Point 5
            [-1,  1,  1],  # Point 6
            [1,  1,  1]   # Point 7
        ],
        'edges': [
            (0, 1), (1, 3), (3, 2), (2, 0),  # Bottom face
            (4, 5), (5, 7), (7, 6), (6, 4),  # Top face
            (0, 4), (1, 5), (2, 6), (3, 7)   # Vertical edges
        ]
    },

    '8': {
        'name': 'octahedron',
        'corners': [
            [1,  0,  0],  # Point 0 - right
            [-1,  0,  0],  # Point 1 - left
            [0,  1,  0],  # Point 2 - top
            [0, -1,  0],  # Point 3 - bottom
            [0,  0,  1],  # Point 4 - front
            [0,  0, -1]   # Point 5 - back
        ],
        'edges': [
            (0, 2), (0, 3), (0, 4), (0, 5),  # Edges from right vertex
            (1, 2), (1, 3), (1, 4), (1, 5),  # Edges from left vertex
            (2, 4), (2, 5),                  # Edges from top vertex
            (3, 4), (3, 5)                   # Edges from bottom vertex
        ]
    },

    '10': {
        'name': 'pentagonal trapezohedron',
        'corners': [
            [0,  0,  1],  # Point 0 - top
            [0,  0, -1],  # Point 1 - bottom
            # Top pentagon (z = 0.5)
            [math.cos(0 * 2*math.pi/5), math.sin(0 *
                                                 2*math.pi/5), 0.5],      # Point 2
            [math.cos(1 * 2*math.pi/5), math.sin(1 *
                                                 2*math.pi/5), 0.5],      # Point 3
            [math.cos(2 * 2*math.pi/5), math.sin(2 *
                                                 2*math.pi/5), 0.5],      # Point 4
            [math.cos(3 * 2*math.pi/5), math.sin(3 *
                                                 2*math.pi/5), 0.5],      # Point 5
            [math.cos(4 * 2*math.pi/5), math.sin(4 *
                                                 2*math.pi/5), 0.5],      # Point 6
            # Bottom pentagon (z = -0.5, rotated 36 degrees)
            [math.cos(0.5 * 2*math.pi/5), math.sin(0.5 *
                                                   2*math.pi/5), -0.5],  # Point 7
            [math.cos(1.5 * 2*math.pi/5), math.sin(1.5 *
                                                   2*math.pi/5), -0.5],  # Point 8
            [math.cos(2.5 * 2*math.pi/5), math.sin(2.5 *
                                                   2*math.pi/5), -0.5],  # Point 9
            [math.cos(3.5 * 2*math.pi/5), math.sin(3.5 *
                                                   2*math.pi/5), -0.5],  # Point 10
            [math.cos(4.5 * 2*math.pi/5), math.sin(4.5 *
                                                   2*math.pi/5), -0.5]  # Point 11
        ],
        'edges': [
            # Top vertex to top pentagon
            (0, 2), (0, 3), (0, 4), (0, 5), (0, 6),
            # Top pentagon edges
            (2, 3), (3, 4), (4, 5), (5, 6), (6, 2),
            # Top pentagon to bottom pentagon (zigzag)
            (2, 7), (3, 8), (4, 9), (5, 10), (6, 11),
            # Bottom pentagon edges
            (7, 8), (8, 9), (9, 10), (10, 11), (11, 7),
            # Bottom pentagon to bottom vertex
            (7, 1), (8, 1), (9, 1), (10, 1), (11, 1)
        ]
    },

    '12': {
        'name': 'dodecahedron',
        'corners': [
            # Cube vertices (±1, ±1, ±1)
            [1,  1,  1],  # Point 0
            [1,  1, -1],  # Point 1
            [1, -1,  1],  # Point 2
            [1, -1, -1],  # Point 3
            [-1,  1,  1],  # Point 4
            [-1,  1, -1],  # Point 5
            [-1, -1,  1],  # Point 6
            [-1, -1, -1],  # Point 7
            # Rectangular face centers (0, ±1/φ, ±φ)
            [0,  1/PHI,  PHI],  # Point 8
            [0,  1/PHI, -PHI],  # Point 9
            [0, -1/PHI,  PHI],  # Point 10
            [0, -1/PHI, -PHI],  # Point 11
            # Rectangular face centers (±1/φ, ±φ, 0)
            [1/PHI,  PHI,  0],  # Point 12
            [1/PHI, -PHI,  0],  # Point 13
            [-1/PHI,  PHI,  0],  # Point 14
            [-1/PHI, -PHI,  0],  # Point 15
            # Rectangular face centers (±φ, 0, ±1/φ)
            [PHI,  0,  1/PHI],  # Point 16
            [PHI,  0, -1/PHI],  # Point 17
            [-PHI,  0,  1/PHI],  # Point 18
            [-PHI,  0, -1/PHI]   # Point 19
        ],
        'edges': [
            (0, 8), (0, 12), (0, 16),
            (1, 9), (1, 12), (1, 17),
            (2, 10), (2, 13), (2, 16),
            (3, 11), (3, 13), (3, 17),
            (4, 8), (4, 14), (4, 18),
            (5, 9), (5, 14), (5, 19),
            (6, 10), (6, 15), (6, 18),
            (7, 11), (7, 15), (7, 19),
            (8, 10), (9, 11), (12, 14), (13, 15),
            (16, 17), (18, 19),
            (8, 12), (10, 16), (9, 17), (11, 13),
            (14, 18), (15, 19), (12, 17), (13, 16),
            (14, 9), (15, 11), (18, 10), (19, 8)
        ]
    },

    '20': {
        'name': 'icosahedron',
        'corners': [
            [0,  1,  PHI],  # Point 0
            [0, -1,  PHI],  # Point 1
            [0,  1, -PHI],  # Point 2
            [0, -1, -PHI],  # Point 3
            [1,  PHI,  0],  # Point 4
            [-1,  PHI,  0],  # Point 5
            [1, -PHI,  0],  # Point 6
            [-1, -PHI,  0],  # Point 7
            [PHI,  0,  1],  # Point 8
            [-PHI,  0,  1],  # Point 9
            [PHI,  0, -1],  # Point 10
            [-PHI,  0, -1]   # Point 11
        ],
        'edges': [
            (0, 1), (0, 4), (0, 5), (0, 8), (0, 9),
            (1, 6), (1, 7), (1, 8), (1, 9),
            (2, 3), (2, 4), (2, 5), (2, 10), (2, 11),
            (3, 6), (3, 7), (3, 10), (3, 11),
            (4, 5), (4, 8), (4, 10),
            (5, 9), (5, 11),
            (6, 7), (6, 8), (6, 10),
            (7, 9), (7, 11),
            (8, 10),
            (9, 11)
        ]
    }
}


def plot_more_points(coords):
    """
    Renders a list of 2D points as ASCII art in the terminal.

    Prints a character for each point with spaces for empty cells.

    Args:
        coords: List or tuple of (x, y) coordinate tuples, e.g. [(0,0), (1,2), (3,4)]
    """

    # Validate input format
    if type(coords[0]) is int or type(coords[0]) is str:
        raise TypeError('plot_more_points() takes list or tuple of points.')

    # Render the grid
    for y in range(int(screen_height)):
        for x in range(int(screen_width)):
            if (x, y) in coords:
                print('█', end='', flush=False)
            else:
                print(' ', end='', flush=False)
        print(flush=False)


def connect(start, endpoint):
    """
    Function using bresenham's line algorithm to connect two points linearly in 2D space.

    INPUT

    Start: first point. (x,y)

    Endpoint: point to which start is to be connected to.

    OUTPUT

    line: array of points connected linearly in gridspace, including the start and endpoint.
    """
    x0, y0 = start

    x1, y1 = endpoint

    line = []

    dx = abs(x1 - x0)

    dy = abs(y1 - y0)

    if x0 < x1:
        sx = 1
    else:
        sx = -1

    if y0 < y1:
        sy = 1
    else:
        sy = -1

    err = dx - dy

    # Current position
    x, y = x0, y0

    while True:

        # Calculate error for next step
        e2 = 2 * err

        # Step in x
        if e2 > -dy:
            err -= dy
            x += sx

        # Step in y
        if e2 < dx:
            err += dx
            y += sy

        # Check if we've reached the endpoint
        if x == x1 and y == y1:
            break

        # Add current point to line - putting this at the bottom of iterations and breaks ensures no dupe start and endpoint
        line.append((x, y))

    return line


def project_3d_to_2d(point, scale):
    """
    Projects a 3D point onto a 2D screen using orthographic projection.

    Ignores the z-coordinate and centers the projection on the screen.
    X-axis is scaled 2x to compensate for terminal character aspect ratio.

    Args:
        point: 3D coordinate tuple (x, y, z)
        scale: Multiplier to enlarge the projected image

    Returns:
        (x_2d, y_2d): 2D screen coordinates centered at (screen_width/2, screen_height/2)

    Note:
        Returned coordinates may be negative or exceed screen bounds depending
        on input values - caller should validate scale and translation.
    """
    x, y, z = point

    x_2d = int(x * 2 * scale + screen_width//2)
    y_2d = int(y * scale + screen_height//2)

    return (x_2d, y_2d)


def rotate_frame_z(corners, angle):
    """
    Rotates 3D points around the z-axis.

    Args:
        corners: List of 3D coordinates [(x, y, z), ...]
        angle: Rotation angle in radians

    Returns:
        List of rotated 3D coordinates, or original corners if angle is 0
    """
    if angle:
        rotated_corners = []
        for corner in corners:
            x, y, z = corner
            x_r = x * math.cos(angle) - y * math.sin(angle)
            y_r = x * math.sin(angle) + y * math.cos(angle)
            z_r = z
            rotated_corners.append([x_r, y_r, z_r])
        return rotated_corners
    else:
        return corners


def rotate_frame_x(corners, angle):
    """
    Rotates 3D points around the x-axis.

    Args:
        corners: List of 3D coordinates [(x, y, z), ...]
        angle: Rotation angle in radians

    Returns:
        List of rotated 3D coordinates, or original corners if angle is 0
    """
    if angle:
        rotated_corners = []
        for corner in corners:
            x, y, z = corner
            x_r = x
            y_r = y * math.cos(angle) - z * math.sin(angle)
            z_r = y * math.sin(angle) + z * math.cos(angle)
            rotated_corners.append([x_r, y_r, z_r])
        return rotated_corners
    else:
        return corners


def rotate_frame_y(corners, angle):
    """
    Rotates 3D points around the y-axis.

    Args:
        corners: List of 3D coordinates [(x, y, z), ...]
        angle: Rotation angle in radians

    Returns:
        List of rotated 3D coordinates, or original corners if angle is 0
    """
    if angle:
        rotated_corners = []
        for corner in corners:
            x, y, z = corner
            x_r = x * math.cos(angle) + z * math.sin(angle)
            y_r = y
            z_r = -x * math.sin(angle) + z * math.cos(angle)
            rotated_corners.append([x_r, y_r, z_r])
        return rotated_corners
    else:
        return corners


def render_frame(corners, shape, scale, text):
    """
    Renders a single frame of a 3D shape by projecting it to 2D and drawing edges.

    Pipeline: 3D corners → 2D projection → edge generation → render to screen

    Args:
        corners: List of 3D coordinates defining the shape's vertices
        shape: String identifier for shape type (e.g., 'cube', 'tetrahedron')
               Used to lookup edge connections in dice_dict
        scale: Scaling factor for projection

    Side effects:
        Uses global variables screen_width and screen_height
    """
    global screen_width, screen_height  # moved here because this function is called first

    # Project 3D corners to 2D screen space
    corners_2d = []

    for corner in corners:
        screen_point = project_3d_to_2d(corner, scale)
        corners_2d.append(screen_point)

    # Generate edge connections between corners
    for from_corner_i, to_corner_i in dice_dict[shape[1:]]['edges']:
        cube_2d_edge = connect(
            corners_2d[from_corner_i], corners_2d[to_corner_i])
        corners_2d.extend(cube_2d_edge)

    # Remove duplicate points and render
    corners_2d = list(frozenset(corners_2d))
    plot_more_points(corners_2d)
    # print(flush=False)
    # print(
    # f'The shape is a {dice_dict[shape[1:]]["name"]}. Press Ctrl-C to quit.', end='', flush=True)
    rich.print(f"[{text_colour}]{text}[/{text_colour}]", end='', flush=True)


def rotate(shape, text, angles=[x_rotation_speed, y_rotation_speed, z_rotation_speed], duration=False):
    """
    Magnum Opus of this file. Animates a 3D shape rotating around all three axes.

    Args:
        shape: String identifier for shape type (e.g., 'd6', 'cube', 'tetrahedron')
        text: Text to display under shape
        angles: Tuple of (x_rot, y_rot, z_rot) rotation increments per frame in radians. Its
        effectively rotation speeds
        scale: Scaling factor for projection (default: 5). How big do you want the shape?
        duration: duration of animation in seconds. Rotates indefinitely by default.

    Process:
        For each frame: render → rotate → clear screen → repeat
    """

    try:
        # handle errors below
        if type(shape) != str:
            raise TypeError('Shape name must be a string')

        shape = shape.lower()  # set to lowercase to handle stuff like Cube, CUBE, CuBE etc

        shape_names = [value['name'] for value in dice_dict.values(
        )] + ['d' + sides for sides in dice_dict.keys()]

        if shape not in shape_names:
            raise ValueError(
                f'Invalid shape. Please choose from {shape_names}')

        scale_map = {'d4': 5, 'd6': 5,
                     'd8': 8, 'd10': 8, 'd12': 6, 'd20': 5}

        scale = scale_map[shape]

        x_rot, y_rot, z_rot = angles
        corners_3d = dice_dict[shape[1:]]['corners']

        # Case for when we run it for given duration
        if duration:
            start_time = time.time()

        while True:
            if duration and time.time() - start_time >= duration:
                break

            render_frame(corners_3d, shape, scale, text)

            # Apply rotations around each axis
            corners_3d = rotate_frame_x(corners_3d, x_rot)
            corners_3d = rotate_frame_y(corners_3d, y_rot)
            corners_3d = rotate_frame_z(corners_3d, z_rot)

            time.sleep(pause_amount)

            # Clear screen for next frame
            if sys.platform == 'win32':
                os.system('cls')
            else:
                os.system('clear')

    except KeyboardInterrupt:
        sys.exit()  # When Ctrl-C is pressed, end the program.


# rotate(shape, '', rotate_speed, scale=scaled)
