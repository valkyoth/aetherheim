//! Database-neutral proof-readiness contracts.
//!
//! These contracts do not integrate Skrifheim. They preserve truthful
//! assurance labels for possible post-1.0 authority backends.

#![no_std]
#![forbid(unsafe_code)]

/// Local authentication evidence labels. Workload and user evidence
/// require different policies. Standards mappings require separate review.
///
/// ```compile_fail
/// use aetherheim_proof_core::AuthenticationAssurance::*;
/// let stronger = Workload > MultiFactor;
/// ```
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum AuthenticationAssurance {
    /// Public audience without an authenticated principal.
    Anonymous,
    /// Evidence of a single factor.
    SingleFactor,
    /// Evidence of distinct authentication factors.
    MultiFactor,
    /// Evidence bound to a service identity.
    Workload,
}

/// The truthful provenance claim associated with an operation.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Attribution {
    /// The service associated the action with an authenticated account.
    Attributed,
    /// Aetherheim attested an actor-bound validated command.
    ServiceAttested,
    /// A user completed an explicit step-up approval.
    UserApproved,
    /// A user-controlled or enterprise-issued key signed the exact intent.
    UserSigned,
    /// Multiple authorised approvers satisfied a declared quorum.
    QuorumApproved,
    /// Imported source data named an author without cryptographic proof.
    ImportAttributed,
    /// A deterministic system process derived the result.
    SystemDerived,
    /// A named extension derived the result under a grant.
    PluginDerived,
    /// An AI worker produced an artifact not yet reviewed by a human.
    AiDerivedUnreviewed,
    /// A human reviewed an AI-derived artifact.
    AiDerivedReviewed,
}

/// A decision label for evidence only. Applying obligations belongs to the
/// policy service. This label cannot grant access.
///
/// ```compile_fail
/// use aetherheim_proof_core::Decision;
/// let allowed = Decision::Redact.may_proceed();
/// ```
#[must_use]
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Decision {
    /// The operation is allowed without additional constraints.
    Allow,
    /// The operation is allowed under explicit constraints.
    ConstrainedAllow,
    /// Protected fields must be redacted.
    Redact,
    /// A bound approval is required before continuing.
    ApprovalRequired,
    /// The operation is denied.
    Deny,
    /// More verified evidence is required before deciding.
    MoreEvidenceRequired,
}

#[cfg(test)]
mod tests {
    use super::{Attribution, AuthenticationAssurance, Decision};

    #[test]
    fn obligations_are_distinct_from_unconditional_allow() {
        assert_ne!(Decision::Allow, Decision::Redact);
        assert_ne!(Decision::Allow, Decision::ConstrainedAllow);
        assert_ne!(
            AuthenticationAssurance::Anonymous,
            AuthenticationAssurance::Workload
        );
    }

    #[test]
    fn imported_attribution_is_distinct_from_user_signature() {
        assert_ne!(Attribution::ImportAttributed, Attribution::UserSigned);
    }
}
