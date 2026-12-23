// c_src/maths/camera/camera.h

#ifndef CAR_GAME_CAMERA_H
#define CAR_GAME_CAMERA_H

#include <stdbool.h>

typedef struct {
    double distance;
    double reverse_timer;
    double reverse_yaw_offset;
    double manual_yaw_offset;
    double orbit_return_timer;
} CameraState;

typedef struct {
    double height;
    double reverse_delay;
    double flip_speed;
    double min_distance;
    double max_distance;
    double zoom_speed;
    double orbit_speed;
    double orbit_return_delay;
    double orbit_return_speed;
} CameraParams;

typedef struct {
    double pos_x;
    double pos_y;
    double pos_z;
    double target_x;
    double target_y;
    double target_z;
} CameraOutput;

double camera_wrap_angle(double angle);

void camera_update_state(CameraState *state, const CameraParams *params, double dt, double car_x,
                         double car_y, double car_z, double car_yaw, bool is_reversing, double zoom,
                         double orbit, bool is_driving, CameraOutput *out);

#endif /* CAR_GAME_CAMERA_H */