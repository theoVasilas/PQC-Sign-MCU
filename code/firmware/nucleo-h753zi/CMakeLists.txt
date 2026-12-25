cmake_minimum_required(VERSION 3.22)

#
# This file is generated only once,
# and is not re-generated if converter is called multiple times.
#
# User is free to modify the file as much as necessary
#

# Setup compiler settings
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS ON)


# Define the build type
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Debug")
endif()

# Set the project name
set(CMAKE_PROJECT_NAME nucleo-h753zi)

# Enable compile command to ease indexing with e.g. clangd
set(CMAKE_EXPORT_COMPILE_COMMANDS TRUE)

# Core project settings
project(${CMAKE_PROJECT_NAME})
message("Build type: " ${CMAKE_BUILD_TYPE})

# Enable CMake support for ASM and C languages
enable_language(C ASM)

# Scripted Release measurements use a separate build directory.
option(PQC_RELEASE_O0 "Disable compiler optimisation for Release measurements" OFF)
# Leave normal Release presets unchanged unless a measurement requests a level.
set(PQC_RELEASE_OPT "" CACHE STRING "Release optimisation for measurements (O0, O1, O2, O3, Os)")
if(PQC_RELEASE_OPT STREQUAL "" AND PQC_RELEASE_O0)
    # Compatibility with the original -DPQC_RELEASE_O0=ON command.
    set(PQC_RELEASE_OPT "O0")
endif()
if(NOT PQC_RELEASE_OPT STREQUAL "")
    if(NOT PQC_RELEASE_OPT MATCHES "^O([0-3]|s)$")
        message(FATAL_ERROR "Unsupported PQC_RELEASE_OPT: ${PQC_RELEASE_OPT}")
    endif()
    set(CMAKE_C_FLAGS_RELEASE "-${PQC_RELEASE_OPT} -g0")
    set(CMAKE_ASM_FLAGS_RELEASE "-${PQC_RELEASE_OPT} -g0")
endif()

# Create an executable object type
add_executable(${CMAKE_PROJECT_NAME})

# Add STM32CubeMX generated sources
add_subdirectory(cmake/stm32cubemx)

target_sources(${CMAKE_PROJECT_NAME} PRIVATE Core/Src/udp_lab_ethernet_connection.c)

# Configure the firmware memory layout and selected signature implementation.
include(cmake/memory_layout.cmake)
include(cmake/signatures.cmake)

# Remove wrong libob.a library dependency when using cpp files
list(REMOVE_ITEM CMAKE_C_IMPLICIT_LINK_LIBRARIES ob)

# Add linked libraries
target_link_libraries(${CMAKE_PROJECT_NAME}
    stm32cubemx

    # Add user defined libraries
)
