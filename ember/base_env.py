import gymnasium as gym
import numpy as np

class EmberEnv(gym.Wrapper):
    """The EMBER Wrapper: Injects physical perturbations into any MuJoCo env."""
    def __init__(self, env, gravity=9.81, friction=0.3):
        super().__init__(env)
        self.gravity = gravity
        self.friction = friction
        self._apply_physics()

    def _apply_physics(self):
        # Update gravity in the MuJoCo model
        if hasattr(self.unwrapped, 'model'):
            self.unwrapped.model.opt.gravity[2] = -self.gravity
            # Update friction for all geoms
            self.unwrapped.model.geom_friction[:] = self.friction

    def reset(self, **kwargs):
        obs, info = self.env.reset(**kwargs)
        self._apply_physics()
        return obs, info