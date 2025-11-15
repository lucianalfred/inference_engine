import streamlit as st
from text_processor import extract_from_text
from kb import KnowledgeBase
from inference import ForwardChainer
from proof_visualizer import build_graph_fr