"""
YAML to SQL Converter

Convert YAML schema definitions to SQL CREATE TABLE statements.
"""

from .main import convert_yaml_to_sql

__version__ = "1.0.0"
__author__ = "Johan Rémy"
__email__ = "johan@graines-digitales.fr"

__all__ = ["convert_yaml_to_sql"]
