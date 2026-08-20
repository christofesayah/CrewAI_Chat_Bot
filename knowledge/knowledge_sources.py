from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource
from crewai.knowledge.source.pdf_knowledge_source import PDFKnowledgeSource

user_information = TextFileKnowledgeSource(
    file_paths=["user_information.txt"]
)

instruction_sets = PDFKnowledgeSource(
    file_paths=["Chapter 12-13 -  Instruction Sets & Addressing Modes.pdf"]
)