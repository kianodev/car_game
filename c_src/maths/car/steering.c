// c_src/maths/car/steering.c

#include "car.h"
#include <math.h>

double car_compute_turn_speed(double velocity, const CarParams *params) {
    double speed = fabs(velocity);
    if (speed == 0.0) {
        return 0.0;
    }

    double low_factor = 1.0;
    if (params->min_turn_speed_threshold > 0.0) {
        low_factor = fmin(1.0, speed / params->min_turn_speed_threshold);
    }

    double high_factor = 1.0 / (1.0 + params->high_speed_turn_falloff * speed);

    return params->turn_speed * low_factor * high_factor;
}