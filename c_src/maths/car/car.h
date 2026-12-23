// c_src/maths/car/car.h

#ifndef CAR_GAME_CAR_H
#define CAR_GAME_CAR_H

#include <stdbool.h>

typedef struct {
    double x;
    double z;
    double yaw;
    double velocity;
    bool brake_locked;
} CarState;

typedef struct {
    double max_speed;
    double max_reverse_speed;
    double acceleration;
    double drag;
    double turn_speed;
    double min_turn_speed_threshold;
    double high_speed_turn_falloff;
} CarParams;

double car_compute_turn_speed(double velocity, const CarParams *params);

void car_update_state(CarState *state, const CarParams *params, double dt, double throttle,
                      double steering);

#endif /* CAR_GAME_CAR_H */