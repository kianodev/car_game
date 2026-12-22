// c_src/maths/maths.c

#define PY_SSIZE_T_CLEAN
#include <Python.h>

static PyObject *method_ping(PyObject *self, PyObject *args) {
    return PyLong_FromLong(42);
}

static PyMethodDef MathsMethods[] = {
    {"ping", method_ping, METH_NOARGS, "Health check ping."},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef mathsmodule = {PyModuleDef_HEAD_INIT, "_native_maths",
                                         "Car Game native maths and physics.", -1, MathsMethods};

PyMODINIT_FUNC PyInit__native_maths(void) {
    return PyModule_Create(&mathsmodule);
}