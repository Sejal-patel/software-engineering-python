### Exception handling

- gracefully handle some unwanted events.
- Specify the specific exception in except block, otherwise one will never know what exception was raised.
- places where the exceptions previous block needs to successfully execute to move to next functionality, in that case if any exception raises in previous functionality then we need to only raise the exception but not handle it using try-except.
- finally block, no matter what exception occurs in try block or even in execpt block, the finally block definitely executes.
