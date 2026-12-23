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
} CarParams;

void car_update_state(CarState *state, const CarParams *params, double dt, double throttle,
                      double steering);

#endif /* CAR_GAME_CAR_H */