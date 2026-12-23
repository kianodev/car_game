// c_src/maths/car/car.c

#include "car.h"
#include <math.h>

static const double PHYSICS_STEP_DT = 1.0 / 240.0;

static void car_step_once(CarState *state, const CarParams *params, double dt, double throttle,
                          double steering) {
    if (throttle == 0.0) {
        state->brake_locked = false;
        if (state->velocity > 0.0) {
            state->velocity = fmax(0.0, state->velocity - params->drag * dt);
        } else if (state->velocity < 0.0) {
            state->velocity = fmin(0.0, state->velocity + params->drag * dt);
        }
    } else if (throttle > 0.0) {
        if (state->velocity < 0.0) {
            state->velocity = fmin(0.0, state->velocity + params->acceleration * dt);
            if (state->velocity == 0.0) {
                state->brake_locked = true;
            }
        } else if (!state->brake_locked) {
            state->velocity = fmin(params->max_speed, state->velocity + params->acceleration * dt);
        }
    } else {
        if (state->velocity > 0.0) {
            state->velocity = fmax(0.0, state->velocity - params->acceleration * dt);
            if (state->velocity == 0.0) {
                state->brake_locked = true;
            }
        } else if (!state->brake_locked) {
            state->velocity =
                fmax(-params->max_reverse_speed, state->velocity - params->acceleration * dt);
        }
    }

    if (state->velocity != 0.0) {
        double direction = (state->velocity > 0.0) ? 1.0 : -1.0;
        double effective_turn_speed = car_compute_turn_speed(state->velocity, params);
        state->yaw += steering * direction * effective_turn_speed * dt;
    }

    state->x -= sin(state->yaw) * state->velocity * dt;
    state->z -= cos(state->yaw) * state->velocity * dt;
}

void car_update_state(CarState *state, const CarParams *params, double dt, double throttle,
                      double steering) {
    if (dt <= 0.0) {
        return;
    }

    double remaining = dt;
    while (remaining > PHYSICS_STEP_DT) {
        car_step_once(state, params, PHYSICS_STEP_DT, throttle, steering);
        remaining -= PHYSICS_STEP_DT;
    }

    if (remaining > 0.0) {
        car_step_once(state, params, remaining, throttle, steering);
    }
}