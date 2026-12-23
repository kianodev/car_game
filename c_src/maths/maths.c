// c_src/maths/maths.c

#define PY_SSIZE_T_CLEAN
#include "camera/camera.h"
#include "car/car.h"
#include <Python.h>

static PyObject *method_ping(PyObject *self, PyObject *args) {
    return PyLong_FromLong(42);
}

static PyObject *method_wrap_angle(PyObject *self, PyObject *args) {
    double angle = 0.0;
    if (!PyArg_ParseTuple(args, "d", &angle)) {
        return NULL;
    }
    return PyFloat_FromDouble(camera_wrap_angle(angle));
}

static PyObject *method_compute_turn_speed(PyObject *self, PyObject *args) {
    double velocity = 0.0;
    CarParams params = {0};

    if (!PyArg_ParseTuple(args, "dddd", &velocity, &params.turn_speed,
                          &params.min_turn_speed_threshold, &params.high_speed_turn_falloff)) {
        return NULL;
    }

    return PyFloat_FromDouble(car_compute_turn_speed(velocity, &params));
}

static PyObject *method_camera_update(PyObject *self, PyObject *args) {
    CameraState state;
    CameraParams params;
    CameraOutput out;
    double dt = 0.0;
    double car_x = 0.0;
    double car_y = 0.0;
    double car_z = 0.0;
    double car_yaw = 0.0;
    int is_reversing = 0;
    double zoom = 0.0;
    double orbit = 0.0;
    int is_driving = 0;

    if (!PyArg_ParseTuple(args, "dddddddddddddddddddpddp", &state.distance, &state.reverse_timer,
                          &state.reverse_yaw_offset, &state.manual_yaw_offset,
                          &state.orbit_return_timer, &params.height, &params.reverse_delay,
                          &params.flip_speed, &params.min_distance, &params.max_distance,
                          &params.zoom_speed, &params.orbit_speed, &params.orbit_return_delay,
                          &params.orbit_return_speed, &dt, &car_x, &car_y, &car_z, &car_yaw,
                          &is_reversing, &zoom, &orbit, &is_driving)) {
        return NULL;
    }

    camera_update_state(&state, &params, dt, car_x, car_y, car_z, car_yaw, is_reversing != 0, zoom,
                        orbit, is_driving != 0, &out);

    return Py_BuildValue("(ddddddddddd)", state.distance, state.reverse_timer,
                         state.reverse_yaw_offset, state.manual_yaw_offset,
                         state.orbit_return_timer, out.target_x, out.target_y, out.target_z,
                         out.pos_x, out.pos_y, out.pos_z);
}

static PyObject *method_car_update(PyObject *self, PyObject *args) {
    CarState state;
    CarParams params;
    int brake_locked = 0;
    double dt = 0.0;
    double throttle = 0.0;
    double steering = 0.0;

    if (!PyArg_ParseTuple(args, "ddddpdddddddddd", &state.x, &state.z, &state.yaw, &state.velocity,
                          &brake_locked, &params.max_speed, &params.max_reverse_speed,
                          &params.acceleration, &params.drag, &params.turn_speed,
                          &params.min_turn_speed_threshold, &params.high_speed_turn_falloff, &dt,
                          &throttle, &steering)) {
        return NULL;
    }

    state.brake_locked = brake_locked != 0;
    car_update_state(&state, &params, dt, throttle, steering);

    return Py_BuildValue("(ddddO)", state.x, state.z, state.yaw, state.velocity,
                         state.brake_locked ? Py_True : Py_False);
}

static PyMethodDef MathsMethods[] = {
    {"ping", method_ping, METH_NOARGS, "Health check ping."},
    {"compute_turn_speed", method_compute_turn_speed, METH_VARARGS,
     "Compute velocity-scaled turn speed."},
    {"car_update", method_car_update, METH_VARARGS, "Step car physics natively."},
    {"wrap_angle", method_wrap_angle, METH_VARARGS, "Wrap angle to [-pi, pi]."},
    {"camera_update", method_camera_update, METH_VARARGS, "Step camera maths natively."},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef mathsmodule = {PyModuleDef_HEAD_INIT, "_native_maths",
                                         "Car Game native maths and physics.", -1, MathsMethods};

PyMODINIT_FUNC PyInit__native_maths(void) {
    return PyModule_Create(&mathsmodule);
}