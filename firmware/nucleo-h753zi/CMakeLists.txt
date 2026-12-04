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

# Create an executable object type
add_executable(${CMAKE_PROJECT_NAME})

# Add STM32CubeMX generated sources
add_subdirectory(cmake/stm32cubemx)

# Link directories setup
target_link_directories(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined library search paths
)

# PQClean is shared with the host build, two directories above this project.
set(PQCLEAN_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../../external/PQClean")
set(MLDSA44_DIR "${PQCLEAN_DIR}/crypto_sign/ml-dsa-44/clean")

# Compile the algorithm, SHAKE and the STM32 application files.
target_sources(${CMAKE_PROJECT_NAME} PRIVATE
    "${MLDSA44_DIR}/ntt.c"
    "${MLDSA44_DIR}/packing.c"
    "${MLDSA44_DIR}/poly.c"
    "${MLDSA44_DIR}/polyvec.c"
    "${MLDSA44_DIR}/reduce.c"
    "${MLDSA44_DIR}/rounding.c"
    "${MLDSA44_DIR}/sign.c"
    "${MLDSA44_DIR}/symmetric-shake.c"
    "${PQCLEAN_DIR}/common/fips202.c"
    Core/Src/randombytes_stm32.c
    Core/Src/pqc_test.c
)

# Header search directories; randombytes is provided by STM32 hardware RNG.
target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE
    "${MLDSA44_DIR}"
    "${PQCLEAN_DIR}/common"
)

# Add project symbols (macros)
target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined symbols
)

# Remove wrong libob.a library dependency when using cpp files
list(REMOVE_ITEM CMAKE_C_IMPLICIT_LINK_LIBRARIES ob)

# Add linked libraries
target_link_libraries(${CMAKE_PROJECT_NAME}
    stm32cubemx

    # Add user defined libraries
)
