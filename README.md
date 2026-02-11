Python Logging Module
1. Log Levels and Their Importance
Log levels are used to categorize the severity of log records and determine which messages should be processed. Python provides five standard levels ranging from DEBUG (the lowest) to CRITICAL (the highest). If no level is explicitly assigned, the logger uses a special level called NOTSET.
	• Importance: Every logger and handler can be assigned a log level. This acts as a gatekeeper; the system will discard any log records that have a level lower than the one configured for that logger or handler.
	
2. Handlers and Customization
Handlers are responsible for directing a log record to a specific output. By default, a logger has no handlers assigned. Common handlers include:
	• StreamHandler: Prints logs to the console.
	• FileHandler: Writes logs to a specific file.
How to Customize Handlers: While the sources do not explicitly detail the code to create a brand-new handler class from scratch, they explain how to customize them:
	• Individual Log Levels: You can set a specific log level for each handler. For example, you can set a file handler to only record CRITICAL messages while a console handler prints INFO and above.
	• Attaching Formatters and Filters: You can attach unique formatters and filters to individual handlers to control their output style and which records they accept.
	
3. Formatters
Formatters are used to customize the visual output of a log record.
	• Standard Creation: You create a formatter by passing a formatting string to the logging.Formatter class and then attaching it to a handler. This string can include plain text and predefined fields like time and log level.
	• Custom Formatters: For advanced needs (like logging in JSON format), you can create a fully custom formatter by extending the logging.Formatter class and implementing the format method.
	
4. Last Resort Handler
The "Last Resort Handler" is a built-in safety mechanism.
	• When it triggers: It is used if and only if a logger has no handlers attached to itself and none of its ancestors.
	• Behavior: It outputs to the console with no formatting and a default log level of WARNING. This explains why, in an unconfigured setup, only messages of level WARNING or higher appear in the console.
	
5. Filters: How They Work
Filters provide an entirely custom way to discard log records based on logic that returns a Boolean (True to keep, False to discard).
	• Inside Code (Logger Level): When a logger creates a record, it first checks its level and its filters. If the filter returns False, the record is dropped before it even reaches a handler.
	• Inside Handlers: Handlers can also have their own filters. This makes handlers highly versatile, as they can filter messages based on specific content (e.g., only printing messages containing a specific string like "oops") regardless of the log level.
	• Creation: Filters can be created by extending the logging.Filter class and implementing the filter method, or by simply creating a function that checks record fields.
	
6. Logger Hierarchy
Python loggers are arranged in a hierarchical family tree with the "root logger" at the top.
	• Naming Convention: Hierarchy is defined using dots in the logger's name (e.g., my_app.database is a child of my_app), which mirrors Python's module structure.
	• Propagation: When a logger processes a record, it passes it to its own handlers and then "propagates" it up to its parent's handlers, and so on, until it hits the root logger.
	• Level/Filter Inheritance: If a child logger is set to NOTSET, it inherits the log level of its first ancestor that has an explicit level set.
	• Important Check Rule: Log level and filter checks only happen at the logger that originally creates the message. Ancestors do not re-check these; they simply process the record through their own handlers. Propagation can be stopped by setting propagate = False.

7. DictConfig (Dictionary Configuration)
dictConfig is a method used to configure logging for complex applications using a dictionary rather than configuring each logger individually in the code.
	• Why it is created: It allows for a centralized, organized approach to managing levels, handlers, and filters across many modules.
	• How it is created: You define a dictionary that must include a version. Within this dictionary, you can define: 
		○ Formatters: Named formatting styles.
		○ Handlers: Definitions for where logs go (console, file, etc.) and which formatters they use.
		○ Loggers: Specific configurations for different parts of your app, specifying which handlers they use and whether they should propagate records to their parents.
The configuration is finalized by passing this dictionary to the logging.config.dictConfig() method.![Uploading image.png…]()
