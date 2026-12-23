# FN-DSA από c-fn-dsa-alt. Δεν χρησιμοποιούμε το sysrng.c για λειτουργικά συστήματα.
if(NOT PQC_ALGORITHM MATCHES "^fn-dsa-(512|1024)$")
    message(FATAL_ERROR "Unsupported FN-DSA variant: ${PQC_ALGORITHM}")
endif()
set(DEGREE "${CMAKE_MATCH_1}")
set(FN_DIR "${PQC_EXTERNAL}/pornin/c-fn-dsa-alt")
target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
    TEST_FNDSA TEST_LOGN=FNDSA_LOGN_${DEGREE} FNDSA_ASM_CORTEXM4=0)
target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE "${FN_DIR}")
foreach(SRC IN ITEMS codec mq sha3 util
        kgen kgen_fxp kgen_gauss kgen_mp31 kgen_ntru kgen_poly kgen_zint31
        sign sign_core sign_fpoly sign_fpr sign_mq2 sign_sampler vrfy)
    target_sources(${CMAKE_PROJECT_NAME} PRIVATE "${FN_DIR}/${SRC}.c")
endforeach()
