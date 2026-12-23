# PQ Code Package: οι φορητές υλοποιήσεις C, χωρίς πρόσθετα αρχεία assembly.
set(PQCP_DIR "${PQC_EXTERNAL}/pq-code-package")
if(PQC_ALGORITHM MATCHES "^ml-dsa-(44|65|87)$")
    set(LEVEL "${CMAKE_MATCH_1}")
    set(MLD_DIR "${PQCP_DIR}/mldsa-native/mldsa")
    target_sources(${CMAKE_PROJECT_NAME} PRIVATE "${MLD_DIR}/mldsa_native.c")
    target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE "${MLD_DIR}")
    target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
        TEST_MLDSA_NATIVE MLD_CONFIG_PARAMETER_SET=${LEVEL} MLD_CONFIG_NAMESPACE_PREFIX=bench_mldsa)
elseif(PQC_ALGORITHM MATCHES "^slh-dsa-(sha2|shake)-(128|192|256)(f|s)$")
    set(HASH "${CMAKE_MATCH_1}")
    set(BITS "${CMAKE_MATCH_2}")
    set(VARIANT "${CMAKE_MATCH_2}${CMAKE_MATCH_3}")
    set(SLH_DIR "${PQCP_DIR}/slhdsa-c")
    # Στατικά μεγέθη για τους πίνακες του pqc_test.c. Τα ελέγχουμε και με το API.
    math(EXPR SLH_N "${BITS} / 8")
    set(SIG_128f 17088)
    set(SIG_128s 7856)
    set(SIG_192f 35664)
    set(SIG_192s 16224)
    set(SIG_256f 49856)
    set(SIG_256s 29792)
    target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
        TEST_SLHDSA TEST_SLH_PARAMS=slh_dsa_${HASH}_${VARIANT}
        TEST_SLH_N=${SLH_N} TEST_SIGNATURE_BYTES=${SIG_${VARIANT}})
    target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE "${SLH_DIR}")
    target_sources(${CMAKE_PROJECT_NAME} PRIVATE "${SLH_DIR}/slh_dsa.c")
    if(HASH STREQUAL "sha2")
        target_sources(${CMAKE_PROJECT_NAME} PRIVATE
            "${SLH_DIR}/slh_sha2.c" "${SLH_DIR}/sha2_256.c" "${SLH_DIR}/sha2_512.c")
    else()
        target_sources(${CMAKE_PROJECT_NAME} PRIVATE
            "${SLH_DIR}/slh_shake.c" "${SLH_DIR}/sha3_api.c" "${SLH_DIR}/sha3_f1600.c")
    endif()
else()
    message(FATAL_ERROR "Unsupported PQ Code Package variant: ${PQC_ALGORITHM}")
endif()
