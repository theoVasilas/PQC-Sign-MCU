# Select and attach the PQClean implementation for this firmware.
# PQClean is shared with the host build, two directories above this project.
set(PQCLEAN_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../../external/PQClean")

# ======================================================================================================================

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

# ======================================================================================================================

# Compile only the selected algorithm. Randomness comes from STM32 HAL RNG.
target_sources(${CMAKE_PROJECT_NAME} PRIVATE
    ${PQC_ALGORITHM_SOURCES}
    "${PQC_HASH_SOURCE}"
    Core/Src/randombytes_stm32.c
    Core/Src/pqc_test.c
    Core/Src/pqc_timer.c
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
