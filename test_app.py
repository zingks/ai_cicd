# test_app.py
import pytest
from app import analyze_sentiment

def test_positive_sentiment():
    """测试一个明确的积极情绪文本"""
    result = analyze_sentiment("This is an amazing product!")
    assert result['label'] == 'POSITIVE'
    assert result['score'] > 0.9

def test_negative_sentiment():
    """测试一个明确的消极情绪文本"""
    result = analyze_sentiment("The experience was terrible and slow.")
    assert result['label'] == 'NEGATIVE'
    assert result['score'] > 0.9

def test_invalid_input():
    """测试当输入为空或无效时，函数是否能正确处理"""
    result_empty = analyze_sentiment(" ")
    assert result_empty['label'] == 'INVALID_INPUT'
    assert result_empty['score'] == 0.0

    result_none = analyze_sentiment(None)
    assert result_none['label'] == 'INVALID_INPUT'
    assert result_none['score'] == 0.0