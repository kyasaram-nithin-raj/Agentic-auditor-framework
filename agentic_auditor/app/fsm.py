from typing import Dict, Any, List, Optional
from .models import Incident, IncidentStatus, AuditEntry
from .security import security_manager
from datetime import datetime, timezone

class StateMachine:
    # Define valid transitions
    TRANSITIONS = {
        IncidentStatus.RECEIVED: [IncidentStatus.ANALYZING, IncidentStatus.FAILED],
        IncidentStatus.ANALYZING: [IncidentStatus.AWAITING_APPROVAL, IncidentStatus.FAILED],
        IncidentStatus.AWAITING_APPROVAL: [IncidentStatus.APPROVED, IncidentStatus.DENIED, IncidentStatus.FAILED],
        IncidentStatus.APPROVED: [IncidentStatus.EXECUTING, IncidentStatus.FAILED],
        IncidentStatus.DENIED: [IncidentStatus.COMPLETED],
        IncidentStatus.EXECUTING: [IncidentStatus.COMPLETED, IncidentStatus.FAILED],
        IncidentStatus.COMPLETED: [],
        IncidentStatus.FAILED: [IncidentStatus.ANALYZING]  # Allow retry from failure
    }

    @staticmethod
    def _normalize_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize an audit entry for consistent signing/verification"""
        normalized = entry.copy()
        if 'signature' in normalized:
            del normalized['signature']
            
        # Convert datetime to ISO string
        if isinstance(normalized.get('timestamp'), datetime):
            normalized['timestamp'] = normalized['timestamp'].isoformat()
            
        # Convert Enums to values
        for key in ['status_from', 'status_to']:
            if hasattr(normalized.get(key), 'value'):
                normalized[key] = normalized[key].value
            elif isinstance(normalized.get(key), IncidentStatus):
                normalized[key] = str(normalized[key])
        
        return normalized

    @staticmethod
    def transition(incident: Incident, next_status: IncidentStatus, actor: str, details: str):
        """Perform a state transition with auditing"""
        current_status = incident.status
        
        if next_status not in StateMachine.TRANSITIONS.get(current_status, []):
            raise ValueError(f"Invalid transition from {current_status} to {next_status}")

        # Create audit entry
        audit_entry = AuditEntry(
            event="STATE_TRANSITION",
            actor=actor,
            status_from=current_status,
            status_to=next_status,
            details=details
        )
        
        # Sign the audit entry for tamper-resistance
        normalized = StateMachine._normalize_entry(audit_entry.model_dump())
        audit_entry.signature = security_manager.sign_event(normalized)
        
        # Update incident
        incident.status = next_status
        incident.updated_at = datetime.now(timezone.utc)
        # Store as dict with signature
        incident.audit_trail.append(audit_entry.model_dump())

        return incident

    @staticmethod
    def validate_audit_trail(incident: Incident) -> bool:
        """Validate that the audit trail has not been tampered with"""
        for entry in incident.audit_trail:
            signature = entry.get('signature')
            if not signature:
                return False
            
            # Verify signature using the same normalization
            normalized = StateMachine._normalize_entry(entry)
            if security_manager.sign_event(normalized) != signature:
                return False
        return True
