"""Digital filter design with measured, not just predicted, frequency response."""
from .design import design, designed_response, is_stable, measured_gain

__all__ = ["design", "designed_response", "measured_gain", "is_stable"]
