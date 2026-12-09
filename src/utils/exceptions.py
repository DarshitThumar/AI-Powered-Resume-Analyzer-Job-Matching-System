class ResumeAnalyzerError(Exception):
    pass


class InvalidPDFError(ResumeAnalyzerError):
    pass


class EmptyResumeError(ResumeAnalyzerError):
    pass


class InvalidJobDescriptionError(ResumeAnalyzerError):
    pass


class ModelLoadingError(ResumeAnalyzerError):
    pass