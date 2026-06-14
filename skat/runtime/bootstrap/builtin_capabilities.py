"""Built-in capability class paths."""

BUILTIN_CAPABILITY_CLASSES: dict[str, str] = {
    "chat": "skat.capabilities.chat:ChatCapability",
    "deep_solve": "skat.capabilities.deep_solve:DeepSolveCapability",
    "deep_question": "skat.capabilities.deep_question:DeepQuestionCapability",
    "deep_research": "skat.capabilities.deep_research:DeepResearchCapability",
    "math_animator": "skat.capabilities.math_animator:MathAnimatorCapability",
    "visualize": "skat.capabilities.visualize:VisualizeCapability",
    "auto": "skat.capabilities.auto:AutoCapability",
    # --- EduAgent competition extensions ---
    "profile": "skat.capabilities.profile:ProfileCapability",
    "learning_path": "skat.capabilities.learning_path:LearningPathCapability",
    "assessment": "skat.capabilities.assessment:AssessmentCapability",
}
