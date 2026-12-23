# Κοινό firmware. Σε κάθε build συνδέεται μόνο μία βιβλιοθήκη.
set(PQC_LIBRARY "pqclean" CACHE STRING "Signature library")
set_property(CACHE PQC_LIBRARY PROPERTY STRINGS pqclean pqcp pornin)
set(PQC_ALGORITHM "ml-dsa-44" CACHE STRING "Parameter set")
set(PQC_EXTERNAL "${CMAKE_CURRENT_SOURCE_DIR}/../../../external")

target_sources(${CMAKE_PROJECT_NAME} PRIVATE
    Core/Src/randombytes_stm32.c
    Core/Src/pqc_test.c
    Core/Src/pqc_timer.c
)
target_include_directories(${CMAKE_PROJECT_NAME} PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/../../common")
message(STATUS "Signature benchmark: ${PQC_LIBRARY} / ${PQC_ALGORITHM}")

if(PQC_LIBRARY STREQUAL "pqclean")
    include("${CMAKE_CURRENT_LIST_DIR}/pqclean.cmake")
elseif(PQC_LIBRARY STREQUAL "pqcp" OR PQC_LIBRARY STREQUAL "pornin")
    # Η βιβλιοθήκη διακρίνεται και στο CSV, ακόμη και για το ίδιο ML-DSA.
    target_compile_definitions(${CMAKE_PROJECT_NAME} PRIVATE
        TEST_NAME="${PQC_LIBRARY}/${PQC_ALGORITHM}")
    include("${CMAKE_CURRENT_LIST_DIR}/${PQC_LIBRARY}.cmake")
else()
    message(FATAL_ERROR "Unsupported PQC_LIBRARY: ${PQC_LIBRARY}")
endif()
