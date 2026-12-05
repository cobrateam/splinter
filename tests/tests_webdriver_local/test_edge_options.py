# Copyright 2025 splinter authors. All rights reserved.
# Use of this source code is governed by a BSD-style
# license that can be found in the LICENSE file.
from unittest.mock import Mock
from unittest.mock import sentinel

import pytest

from selenium.webdriver.edge.options import Options

from splinter import Browser
from splinter import Config
from splinter.driver.webdriver import edge


@pytest.fixture()
def edge_constructor(monkeypatch):
    constructor = Mock()
    monkeypatch.setattr(edge, "Edge", constructor)
    return constructor


def test_edge_forwards_supplied_options(edge_constructor):
    options = Options()
    options.add_argument("--window-size=1024,768")

    Browser("edge", options=options)

    edge_constructor.assert_called_once()
    forwarded_options = edge_constructor.call_args.kwargs["options"]
    assert forwarded_options is options
    assert forwarded_options.arguments == ["--window-size=1024,768"]


def test_edge_creates_default_options(edge_constructor):
    browser = Browser("edge")

    edge_constructor.assert_called_once()
    forwarded = edge_constructor.call_args.kwargs
    assert isinstance(forwarded["options"], Options)
    assert forwarded["options"].arguments == []
    assert forwarded["options"].use_chromium is True
    assert forwarded["service"] is None
    assert browser.config == Config()


def test_edge_applies_config_to_supplied_options_and_forwards_service(edge_constructor):
    options = Options()
    options.add_argument("--window-size=1024,768")
    config = Config(headless=True)
    service = sentinel.edge_service

    browser = Browser("edge", options=options, config=config, service=service, chromium=False)

    edge_constructor.assert_called_once()
    forwarded = edge_constructor.call_args.kwargs
    assert forwarded["options"] is options
    assert forwarded["service"] is service
    assert options.arguments == ["--window-size=1024,768", "--headless", "--disable-gpu"]
    assert options.use_chromium is False
    assert browser.config is config
