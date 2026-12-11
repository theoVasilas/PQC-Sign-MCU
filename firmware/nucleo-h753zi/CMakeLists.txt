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

# ---------- Custom heap and stack layout ----------

# Αντικατάσταση του linker που επιλέγει το παραγόμενο toolchain.
set(PQC_LINKER_SCRIPT "${CMAKE_CURRENT_SOURCE_DIR}/platform/STM32H753xx_AXI_STACK.ld")
set(PQC_GENERATED_LINKER_SCRIPT "${CMAKE_CURRENT_SOURCE_DIR}/STM32H753xx_FLASH.ld")
string(FIND "${CMAKE_EXE_LINKER_FLAGS}" "${PQC_GENERATED_LINKER_SCRIPT}" PQC_LINKER_POSITION)
if(PQC_LINKER_POSITION EQUAL -1)
    message(FATAL_ERROR "Generated linker path not found in CMAKE_EXE_LINKER_FLAGS; check toolchain settings.")
endif()
string(REPLACE "${PQC_GENERATED_LINKER_SCRIPT}" "${PQC_LINKER_SCRIPT}" CMAKE_EXE_LINKER_FLAGS "${CMAKE_EXE_LINKER_FLAGS}")

# Αφαίρεση της παραγόμενης sysmem.c, ώστε να υπάρχει μόνο μία _sbrk().
get_target_property(PQC_FIRMWARE_SOURCES ${CMAKE_PROJECT_NAME} SOURCES)
list(LENGTH PQC_FIRMWARE_SOURCES PQC_SOURCE_COUNT_BEFORE)
list(FILTER PQC_FIRMWARE_SOURCES EXCLUDE REGEX "/Core/Src/sysmem[.]c$")
list(LENGTH PQC_FIRMWARE_SOURCES PQC_SOURCE_COUNT_AFTER)
math(EXPR PQC_REMOVED_SOURCE_COUNT "${PQC_SOURCE_COUNT_BEFORE} - ${PQC_SOURCE_COUNT_AFTER}")
if(NOT PQC_REMOVED_SOURCE_COUNT EQUAL 1)
    message(FATAL_ERROR "Expected one generated sysmem.c source; check the CubeMX source list.")
endif()
set_property(TARGET ${CMAKE_PROJECT_NAME} PROPERTY SOURCES "${PQC_FIRMWARE_SOURCES}")
target_sources(${CMAKE_PROJECT_NAME} PRIVATE platform/sysmem_pqc.c)

# Αλλαγή του linker script πρέπει να προκαλεί νέο linking.
set_property(TARGET ${CMAKE_PROJECT_NAME} APPEND PROPERTY LINK_DEPENDS "${PQC_LINKER_SCRIPT}")
message(STATUS "MCU linker script: ${PQC_LINKER_SCRIPT}")

# Link directories setup
target_link_directories(${CMAKE_PROJECT_NAME} PRIVATE
    # Add user defined library search paths
)
# ==================================== AUTOMATIC WAY TO SELECT ALGORITHM ================================================================
# PQClean is shared with the host build, two directories above this project.
set(PQCLEAN_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../../external/PQClean")

# Select one implementation per firmware build.
set(PQC_SUPPORTED_ALGORITHMS
    ml-dsa-44 ml-dsa-65 ml-dsa-87
    falcon-512 falcon-1024 falcon-padded-512 falcon-padded-1024
    sphincs-sha2-128f-simple sphincs-sha2-128s-simple
    sphincs-sha2-192f-simple sphincs-sha2-192s-simple
    sphincs-sha2-256f-simple sphincs-sha2-256s-simple
    sphincs-shake-128f-simple sphincs-shake-128s-simple
    sphincs-shake-192f-simple sphincs-shake-192s-simple
    sphincs-shake-256f-simple sphincs-shake-256s-simple
)
set(PQC_ALGORITHM "ml-dsa-44" CACHE STRING "PQClean implementation for this firmware")
set_property(CACHE PQC_ALGORITHM PROPERTY STRINGS ${PQC_SUPPORTED_ALGORITHMS})

if(NOT PQC_ALGORITHM IN_LIST PQC_SUPPORTED_ALGORITHMS)
    message(FATAL_ERROR "Unsupported PQC_ALGORITHM: ${PQC_ALGORITHM}. Choose an entry from PQC_SUPPORTED_ALGORITHMS.")
endif()

# All 19 vendored API namespaces use the uppercase name without hyphens.
string(TOUPPER "${PQC_ALGORITHM}" PQC_NAMESPACE)
string(REPLACE "-" "" PQC_NAMESPACE "${PQC_NAMESPACE}")
set(PQC_PREFIX "PQCLEAN_${PQC_NAMESPACE}_CLEAN_")
set(PQC_ALGORITHM_DIR "${PQCLEAN_DIR}/crypto_sign/${PQC_ALGORITHM}/clean")
message(STATUS "MCU signature implementation: ${PQC_ALGORITHM}")

# Select the source list and hash dependency for the chosen family.
if(PQC_ALGORITHM MATCHES "^ml-dsa-")
    set(PQC_SOURCE_NAMES
        ntt.c packing.c poly.c polyvec.c reduce.c rounding.c sign.c symmetric-shake.c
    )
    set(PQC_HASH_SOURCE "${PQCLEAN_DIR}/common/fips202.c")
elseif(PQC_ALGORITHM MATCHES "^falcon-")
    set(PQC_SOURCE_NAMES
        codec.c common.c fft.c fpr.c keygen.c pqclean.c rng.c sign.c vrfy.c
    )
    set(PQC_HASH_SOURCE "${PQCLEAN_DIR}/common/fips202.c")
elseif(PQC_ALGORITHM MATCHES "^sphincs-sha2-")
    set(PQC_SOURCE_NAMES
        address.c context_sha2.c fors.c hash_sha2.c merkle.c sign.c
        thash_sha2_simple.c utils.c utilsx1.c wots.c wotsx1.c
    )
    set(PQC_HASH_SOURCE "${PQCLEAN_DIR}/common/sha2.c")
elseif(PQC_ALGORITHM MATCHES "^sphincs-shake-")
    set(PQC_SOURCE_NAMES
        address.c context_shake.c fors.c hash_shake.c merkle.c sign.c
        thash_shake_simple.c utils.c utilsx1.c wots.c wotsx1.c
    )
    set(PQC_HASH_SOURCE "${PQCLEAN_DIR}/common/fips202.c")
endif()

set(PQC_ALGORITHM_SOURCES)
foreach(PQC_SOURCE_NAME IN LISTS PQC_SOURCE_NAMES)
    list(APPEND PQC_ALGORITHM_SOURCES "${PQC_ALGORITHM_DIR}/${PQC_SOURCE_NAME}")
endforeach()
# ===================================================================================================


# Compile only the selected algorithm. Randomness comes from STM32 HAL RNG.
target_sources(${CMAKE_PROJECT_NAME} PRIVATE
    ${PQC_ALGORITHM_SOURCES}
    "${PQC_HASH_SOURCE}"
    Core/Src/randombytes_stm32.c
    Core/Src/pqc_test.c
)

# Header search directories; randombytes is provided by STM32 hardware RNG.
target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE
    "${PQC_ALGORITHM_DIR}"
    "${PQCLEAN_DIR}/common"
    "${CMAKE_CURRENT_SOURCE_DIR}/../../tests/common"
)

# Add project symbols (macros)
target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
    TEST_PREFIX=${PQC_PREFIX}
)

# Remove wrong libob.a library dependency when using cpp files
list(REMOVE_ITEM CMAKE_C_IMPLICIT_LINK_LIBRARIES ob)

# Add linked libraries
target_link_libraries(${CMAKE_PROJECT_NAME}
    stm32cubemx

    # Add user defined libraries
)
