import ctypes
libfactorial = ctypes.CDLL('./libIntConverter.so')

libfactorial.calculator.argtypes = (ctypes.POINTER(ctypes.c_float),ctypes.c_int,)

libfactorial.calculator.restype = ctypes.POINTER(ctypes.c_int)

def calculator(arr):
    size = len(arr)
    arr_ptr = (ctypes.c_float * size)(*arr)
    result_ptr = libfactorial.calculator(arr_ptr, size)
    result = [result_ptr[i] for i in range(size)]
    return result
