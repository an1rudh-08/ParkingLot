import logging

class ContextualLogging(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        # Instead of relying on the Formatter to find 'gate_id',
        # we bake the context into the string itself.
        context_str = None
        if self.extra:
            context_str = ' '.join([f"[{k}:{v}]" for k, v in self.extra.items()])
        return f"{context_str} {msg}", kwargs

