# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'My First Docs Portal'
copyright = '2026, Rakesh Ranjan Lal'
author = 'Rakesh Ranjan Lal'
release = '0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['myst_parser', 'sphinx_needs']

templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']


# --- Sphinx-Needs Automotive Configuration ---
needs_types = [
    dict(directive="stkh_req",  title="Stakeholder Requirement", prefix="STK_", color="#BFD8D2", style="node"),
    dict(directive="sys_req",   title="System Requirement",      prefix="SYS_", color="#FEDCD2", style="node"),
    dict(directive="test_spec", title="Test Specification",      prefix="TST_", color="#DF744A", style="node"),
]

needs_warnings = {
    "sys_req_without_parent": "type == 'sys_req' and len(links) == 0",
    "test_without_sys_req":   "type == 'test_spec' and len(links) == 0",
}

needs_build_json = True