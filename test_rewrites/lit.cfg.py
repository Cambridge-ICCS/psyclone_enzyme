import os
import platform

import lit
import lit.formats

config.name = 'PSyclone-Enzyme-rewrites'

# Lit supports running multiple format of tests.
# The one we wish to use are 'Shell tests' which run a sequence 
# of commands and verify exit codes
#
# Other formats are supported but not documented very well. We need to refer
# to the module: 
# https://github.com/llvm/llvm-project/blob/8ca2313c0ce041d8f6f2ddc3a5d8271dcaf88db4/llvm/utils/lit/lit/formats/__init__.py
#
# We are still running with external shell which days are numbered... 
# Hence the grace period workaround in LLVM 23
# https://discourse.llvm.org/t/rfc-removal-of-the-lit-external-shell/90951 
#
LLVM_VERSION_MAJOR = lit.__versioninfo__[0]
execute_external = platform.system() != 'Windows'
if LLVM_VERSION_MAJOR >= 23:
    config.test_format = lit.formats.ShTest(execute_external, force_execute_external=True)
else:
    config.test_format = lit.formats.ShTest(execute_external)
config.suffixes = ['.f90']

# Tweak PATH to include the LLVM tools dir so RUN lines can invoke FileCheck
# and friends by their bare names.
config.environment['PATH'] = os.pathsep.join(
    [config.llvm_tools_dir, config.environment['PATH']])

# When running lit the RUN commands do not inherit the parent environment
# So the PSyclone respects the environmental variable that provides config file,
# we need to explicitly pass it.
if os.environ.get('PSYCLONE_CONFIG'):
    config.environment['PSYCLONE_CONFIG'] = os.environ['PSYCLONE_CONFIG']

# Substitutions used by the ! RUN lines. The paths themselves are provided
# by the generated lit.site.cfg.py.
config.substitutions.append(
    ('%FileCheck', os.path.join(config.llvm_tools_dir, 'FileCheck')))

# When executing PSyclone we wish to keep the comments since these contain instructions
# for verification with FileCheck
config.substitutions.append(('%psyclone --keep-comments', config.psyclone_executable))

# Plain PSyclone invocation (lit applies the longer '%psyclone --keep-comments'
# substitution first, so this only matches a bare '%psyclone').
config.substitutions.append(('%psyclone', config.psyclone_executable))

config.substitutions.append(
    ('%gen_psyclone_script',
     os.path.join(config.test_source_root, 'psyclone_scripts',
                  'generate_psyclone_script.py')))
