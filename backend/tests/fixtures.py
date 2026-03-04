"""Extended testing fixtures."""
import pytest
from backend.state.graph_state import create_initial_state

@pytest.fixture
def sample_state():
    return create_initial_state("test")
