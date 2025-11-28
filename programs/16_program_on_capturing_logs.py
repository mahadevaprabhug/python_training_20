"""
Logging Library: To capture logs

https://docs.python.org/3/library/logging.html

Using Logging Library, we will get 3 benifits
1) we can write to file
2) we can use predefined variables like capturing timestamp, filename etc
3). We can easitly categarize messages into INFO,DEBUG, WARNING, ERROR, CRITICAL
"""

print("Configuring logging library")
print("-"*20)
# ----------------

import logging
logging.basicConfig(level=logging.DEBUG, filename="mylogfile.log", filemode="w",
                    format="%(levelname)s : %(filename)s : %(asctime)s : %(message)s")
my_logger = logging.getLogger("My Own Logger")

print("Configuring logger is done, Now we can make use of my_logger to write to log file")

print("#"*40, end="\n\n")
################################


print("Testing  my_logger")
print("-"*20)
# ----------------

my_logger.info("This is my info message")
my_logger.debug("This is my debug message")
my_logger.critical("This is my critical message")
my_logger.error("This is my error message")
my_logger.warning("This is my warning message")

print("Test mesaages are captured in 'mylogfile.log', Please check log file")

print("#"*40, end="\n\n")
################################

print("Capturing below program output in logfile")
print("-"*20)
# ----------------

try:
    my_logger.info("Reached try-block")
    my_logger.info("opening file for writing")
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="w")
    my_logger.info("file open success")
except Exception as e:
    my_logger.info("Reached except-block")
    my_logger.info("In this block, we are handling only open() function error like file-not-found, permission error and so on")
    my_logger.error(f"Error Details : {e}")
else:
    my_logger.info("Reached else-block")
    my_logger.info("Writing to file")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    my_logger.info("All write completed")
finally:
    my_logger.info("Reached finally-block")
    try:
        my_logger.info("Closing file handle")
        my_file_handle.close()
        my_logger.info("File handle closed")
    except Exception as e:
        my_logger.info("Reached except-block")
        my_logger.info("Not able to close file handle")
        my_logger.error(f"Error message is: {e}", )

print("\nprogram log is  captured in 'mylogfile.log', Please check log file\n")

print("#"*40, end="\n\n")
################################
