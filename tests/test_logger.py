from src.common.logger import setup_logger

def test_setup_logger(tmp_path):

    # Create a temporary directory for the log file
    log_directory = tmp_path/"logs"

    #setup the logger
    logger = setup_logger(log_directory)

    #write a test log message
    logger.info("This is a test log message.")

    #check that the log file was created
    log_file_path = log_directory/"ingestion.log"
    assert log_file_path.exists()

    #check that the log file contains the test message
    log_contents = log_file_path.read_text(encoding ="utf-8")
    assert "This is a test log message." in log_contents