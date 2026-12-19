cmake_minimum_required(VERSION 3.16)
project(clay)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(CMAKE_MODULE_PATH "${CMAKE_SOURCE_DIR}/cmake")
find_package(Subversion)
find_package(Mercurial)
find_package(Git)

find_package(Python3 COMPONENTS Interpreter)
include(CPack)

if(UNIX)
    find_program(LLVM_CONFIG llvm-config HINTS "${LLVM_DIR}/bin")
    if(LLVM_CONFIG)
        execute_process(COMMAND "${LLVM_CONFIG}" --cmakedir
            OUTPUT_VARIABLE LLVM_CMAKE_DIR
            OUTPUT_STRIP_TRAILING_WHITESPACE)
    endif()
    find_package(LLVM REQUIRED CONFIG HINTS "${LLVM_CMAKE_DIR}")
    message(STATUS "Using LLVM ${LLVM_PACKAGE_VERSION} from ${LLVM_DIR}")
    set(LLVM_LIBDIR "${LLVM_LIBRARY_DIR}")
    set(LLVM_LIBS LLVM)
elseif(WIN32)
    set(LLVM_DIR "$ENV{ProgramFiles}/LLVM" CACHE PATH "llvm install path")

    if(IS_DIRECTORY ${LLVM_DIR})
        set(CMAKE_MODULE_PATH ${CMAKE_MODULE_PATH} "${LLVM_DIR}/share/llvm/cmake")
        include(LLVMConfig)

        include_directories( ${LLVM_DIR}/include )
        link_directories( ${LLVM_DIR}/lib )
        add_definitions( ${LLVM_DEFINITIONS} )
        llvm_map_components_to_libraries(LLVM_LIBS ${LLVM_TARGETS_TO_BUILD} jit interpreter native asmparser bitreader bitwriter ipo linker)
        find_file(CLANG clang.exe HINTS ${LLVM_DIR}/bin)
    else()
        message(FATAL_ERROR "Could not find LLVM. Try setting LLVM_DIR")
    endif()
    set(CMAKE_REQUIRED_INCLUDES ${LLVM_DIR}/include)
    set(CMAKE_REQUIRED_LIBRARIES ${LLVM_DIR}/lib/libclang.lib)
endif()

set(BUILD_BINDGEN True CACHE BOOL
    "Build the clay-bindgen tool for generating Clay bindings from C header files.")

install(DIRECTORY doc/ DESTINATION share/doc/clay)
install(DIRECTORY examples/ DESTINATION share/doc/clay/examples)
install(DIRECTORY lib-clay DESTINATION lib)

add_subdirectory(compiler)
add_subdirectory(misc)
add_subdirectory(tools)

if(Python3_Interpreter_FOUND)
    add_custom_target(test "${Python3_EXECUTABLE}" "${PROJECT_SOURCE_DIR}/test/runtests.py" --buildflags="-Dtest.minimal")
    add_dependencies(test clay)
endif()
