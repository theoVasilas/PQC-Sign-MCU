# Configure the custom heap and stack layout for the STM32 firmware.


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

# Ελενχος σωστής αφαίρεσης του sysmem.c.
math(EXPR PQC_REMOVED_SOURCE_COUNT "${PQC_SOURCE_COUNT_BEFORE} - ${PQC_SOURCE_COUNT_AFTER}")
if(NOT PQC_REMOVED_SOURCE_COUNT EQUAL 1)
    message(FATAL_ERROR "Expected one generated sysmem.c source; check the CubeMX source list.")
endif()

# προσθήκη της διακια μας sysmem_pqc.c 
set_property(TARGET ${CMAKE_PROJECT_NAME} PROPERTY SOURCES "${PQC_FIRMWARE_SOURCES}")
target_sources(${CMAKE_PROJECT_NAME} PRIVATE platform/sysmem_pqc.c)

# Αλλαγή του linker script πρέπει να προκαλεί νέο linking.
set_property(TARGET ${CMAKE_PROJECT_NAME} APPEND PROPERTY LINK_DEPENDS "${PQC_LINKER_SCRIPT}")
message(STATUS "MCU linker script: ${PQC_LINKER_SCRIPT}")
