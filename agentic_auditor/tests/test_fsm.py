import pytest
from agentic_auditor.app.models import Incident, IncidentStatus, SeverityLevel
from agentic_auditor.app.fsm import StateMachine
from agentic_auditor.app.security import security_manager

def test_valid_transition():
    incident = Incident(
        severity=SeverityLevel.LOW,
        category="test",
        description="test incident"
    )
    
    assert incident.status == IncidentStatus.RECEIVED
    
    StateMachine.transition(incident, IncidentStatus.ANALYZING, "TEST_ACTOR", "Testing transition")
    assert incident.status == IncidentStatus.ANALYZING
    assert len(incident.audit_trail) == 1
    assert incident.audit_trail[0]["status_to"] == IncidentStatus.ANALYZING

def test_invalid_transition():
    incident = Incident(
        severity=SeverityLevel.LOW,
        category="test",
        description="test incident"
    )
    
    # RECEIVED to COMPLETED is not allowed directly
    with pytest.raises(ValueError, match="Invalid transition"):
        StateMachine.transition(incident, IncidentStatus.COMPLETED, "TEST_ACTOR", "Illegal move")

def test_audit_integrity_verification():
    incident = Incident(
        severity=SeverityLevel.LOW,
        category="test",
        description="test incident"
    )
    
    StateMachine.transition(incident, IncidentStatus.ANALYZING, "TEST_ACTOR", "Testing integrity")
    
    # Should be valid initially
    assert StateMachine.validate_audit_trail(incident) == True
    
    # Simulate tampering
    incident.audit_trail[0]["details"] = "TAMPERED DATA"
    
    # Should fail validation
    assert StateMachine.validate_audit_trail(incident) == False

def test_anomaly_detection():
    # Test SQL Injection detection
    sql_threat = "SELECT * FROM users; --"
    anomalies = security_manager.scan_for_anomalies(sql_threat)
    assert any("SQLi" in a for a in anomalies)
    
    # Test XSS detection
    xss_threat = "<script>alert('xss')</script>"
    anomalies = security_manager.scan_for_anomalies(xss_threat)
    assert any("XSS" in a for a in anomalies)
