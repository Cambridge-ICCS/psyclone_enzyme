! RUN: %gen_psyclone_script -t square -m reverse -i implicit -o %t/trans.py
! RUN: %psyclone -s %t/trans.py %s | FileCheck %s

module math
  implicit none

contains

  subroutine square(x, y)
    real, intent(in) :: x
    real, intent(out) :: y
    y = x**2
  end subroutine square

end module math

program main
  use math, only: square
  implicit none
  real :: x, y
! CHECK: real :: dx
! CHECK: real :: dy

  x = 3
  call square(x, y)
! CHECK: dx = 0.0
! CHECK: dy = 1.0
! CHECK: call enzyme_autodiff(square, x, dx, y, dy) 

end program main
