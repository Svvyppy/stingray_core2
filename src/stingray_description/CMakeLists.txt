cmake_minimum_required(VERSION 3.8)
project(stingray_description)
find_package(ament_cmake REQUIRED)

install(DIRECTORY urdf robots meshes launch rviz test/fixtures
  DESTINATION share/${PROJECT_NAME}
  PATTERN "__pycache__" EXCLUDE)
install(FILES README.md DESTINATION share/${PROJECT_NAME})

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(description test/test_description.py)
endif()

ament_package()
