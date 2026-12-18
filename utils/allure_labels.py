"""Make ``allure.dynamic.label(...)`` work under behave.

allure-behave's listener implements ``add_link``/``add_description`` but not
``add_label``, so ``allure.dynamic.label`` is silently dropped in behave runs.
This plugin implements the hook by appending the label to the test currently
open in the allure-behave reporter (the running scenario).
"""
import allure_commons
from allure_commons.model2 import Label


class _BehaveDynamicLabels:
    @allure_commons.hookimpl
    def add_label(self, label_type, labels):
        for plugin in allure_commons.plugin_manager.get_plugins():
            reporter = getattr(plugin, "logger", None)
            get_test = getattr(reporter, "get_test", None)
            if not callable(get_test):
                continue
            test = get_test(None)
            if test is None:
                continue
            for value in labels:
                if not any(l.name == label_type and l.value == value for l in test.labels):
                    test.labels.append(Label(name=label_type, value=value))


_PLUGIN = _BehaveDynamicLabels()


def register_dynamic_labels():
    """Register the plugin once; safe to call repeatedly."""
    if not allure_commons.plugin_manager.is_registered(_PLUGIN):
        allure_commons.plugin_manager.register(_PLUGIN)
