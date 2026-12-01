"""Example module for the demo package"""

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


from statistics import mean, variance


def summarize_data(data):
    """計算平均數與樣本變異數，至少需要兩筆數值。"""
    values = [float(x) for x in data]

    if len(values) < 2:
        raise ValueError("至少需要兩筆資料才能計算樣本變異數")

    return {
        "mean": mean(values),
        "variance": variance(values),
    }
