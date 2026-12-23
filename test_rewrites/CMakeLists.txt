# Lit tests for PSyclone rewrites that run straight from the source tree.
#
# Unlike the tests under ../tests, these are not pre-processed by PSyclone
# at build time; the transformation is applied by the ! RUN: lines. A
# per-site lit.site.cfg.py is generated into the build tree and points
# lit's test_source_root back at this source directory.

configure_lit_site_cfg(
  ${CMAKE_CURRENT_SOURCE_DIR}/lit.site.cfg.py.in
  ${CMAKE_CURRENT_BINARY_DIR}/lit.site.cfg.py MAIN_CONFIG
  ${CMAKE_CURRENT_SOURCE_DIR}/lit.cfg.py)

# Run the lit testsuite.
add_lit_testsuite(
  check-psyclone-enzyme-rewrites
  "Running PSyclone-Enzyme rewrites tests"
  ${CMAKE_CURRENT_BINARY_DIR}
  ARGS
  -v)
set_target_properties(check-psyclone-enzyme-rewrites PROPERTIES FOLDER "Tests")

# Also register with CTest so ``ctest`` picks the suite up from the build
# directory. (add_lit_testsuite only creates a build target.)
add_test(
  NAME psyclone-enzyme-rewrites-lit
  COMMAND ${LLVM_EXTERNAL_LIT} -sv ${CMAKE_CURRENT_BINARY_DIR})
