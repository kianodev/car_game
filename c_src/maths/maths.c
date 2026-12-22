// c_src/maths/maths.c

#define PY_SSIZE_T_CLEAN
#include "car.h"
#include <Python.h>

static PyObject *method_ping(PyObject *self, PyObject *args) {
    return PyLong_FromLong(42);
}

static PyObject *method_car_update(PyObject *self, PyObject *args) {
    CarState state;
    CarParams params;
    int brake_locked = 0;
    double dt = 0.0;
    double throttle = 0.0;
    double steering = 0.0;

    if (!PyArg_ParseTuple(args, "ddddpdddddddd", &state.x, &state.z, &state.yaw, &state.velocity,
                          &brake_locked, &params.max_speed, &params.max_reverse_speed,
                          &params.acceleration, &params.drag, &params.turn_speed, &dt, &throttle,
                          &steering)) {
        return NULL;
    }

    state.brake_locked = brake_locked != 0;
    car_update_state(&state, &params, dt, throttle, steering);

    return Py_BuildValue("(ddddO)", state.x, state.z, state.yaw, state.velocity,
                         state.brake_locked ? Py_True : Py_False);
}

static PyMethodDef MathsMethods[] = {
    {"ping", method_ping, METH_NOARGS, "Health check ping."},
    {"car_update", method_car_update, METH_VARARGS, "Step car physics natively."},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef mathsmodule = {PyModuleDef_HEAD_INIT, "_native_maths",
                                         "Car Game native maths and physics.", -1, MathsMethods};

PyMODINIT_FUNC PyInit__native_maths(void) {
    return PyModule_Create(&mathsmodule);
}