// c_src/maths/camera/camera.c

#include "camera.h"
#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif /* M_PI */

double camera_wrap_angle(double angle) {
    double two_pi = 2.0 * M_PI;
    double wrapped = fmod(angle + M_PI, two_pi);
    if (wrapped < 0.0) {
        wrapped += two_pi;
    }
    return wrapped - M_PI;
}

void camera_update_state(CameraState *state, const CameraParams *params, double dt, double car_x,
                         double car_y, double car_z, double car_yaw, bool is_reversing, double zoom,
                         double orbit, bool is_driving, CameraOutput *out) {
    state->distance -= zoom * params->zoom_speed * dt;
    state->distance = fmax(params->min_distance, fmin(params->max_distance, state->distance));

    if (orbit != 0.0) {
        state->orbit_return_timer = 0.0;
        state->manual_yaw_offset =
            camera_wrap_angle(state->manual_yaw_offset + orbit * params->orbit_speed * dt);
    } else if (is_driving && state->manual_yaw_offset != 0.0) {
        state->orbit_return_timer += dt;
        if (state->orbit_return_timer >= params->orbit_return_delay) {
            double step = params->orbit_return_speed * dt;
            if (state->manual_yaw_offset > 0.0) {
                state->manual_yaw_offset = fmax(0.0, state->manual_yaw_offset - step);
            } else {
                state->manual_yaw_offset = fmin(0.0, state->manual_yaw_offset + step);
            }
        }
    } else {
        state->orbit_return_timer = 0.0;
    }

    if (is_reversing) {
        state->reverse_timer += dt;
    } else {
        state->reverse_timer = 0.0;
    }

    double target_offset = (state->reverse_timer >= params->reverse_delay) ? M_PI : 0.0;
    double step = params->flip_speed * dt;
    if (state->reverse_yaw_offset < target_offset) {
        state->reverse_yaw_offset = fmin(state->reverse_yaw_offset + step, target_offset);
    } else if (state->reverse_yaw_offset > target_offset) {
        state->reverse_yaw_offset = fmax(state->reverse_yaw_offset - step, target_offset);
    }

    double total_yaw = car_yaw + state->reverse_yaw_offset + state->manual_yaw_offset;
    double offset_x = sin(total_yaw) * state->distance;
    double offset_z = cos(total_yaw) * state->distance;

    out->target_x = car_x;
    out->target_y = car_y;
    out->target_z = car_z;
    out->pos_x = car_x + offset_x;
    out->pos_y = car_y + params->height;
    out->pos_z = car_z + offset_z;
}