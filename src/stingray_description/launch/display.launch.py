import xacro
from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def display(context):
    share = get_package_share_path("stingray_description")
    robot = LaunchConfiguration("robot").perform(context)
    profile = share / "robots" / robot
    xml = xacro.process_file(str(profile / "robot.urdf.xacro")).toxml()
    return [
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[{"robot_description": ParameterValue(xml, value_type=str)}],
        ),
        Node(
            package="rviz2",
            executable="rviz2",
            arguments=["-d", str(share / "rviz/description.rviz")],
            condition=IfCondition(LaunchConfiguration("use_rviz")),
        ),
    ]


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "robot",
                default_value="demo",
                choices=sorted(
                    path.parent.name
                    for path in (get_package_share_path("stingray_description") / "robots").glob(
                        "*/robot.urdf.xacro"
                    )
                ),
                description="demo — учебная модель с условными размерами",
            ),
            DeclareLaunchArgument("use_rviz", default_value="true"),
            OpaqueFunction(function=display),
        ]
    )
