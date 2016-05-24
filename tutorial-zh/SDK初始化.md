## 初始化

Union广告SDK在使用任何广告功能前**必须初始化**，否则会引发程序**崩溃**等异常情况。

SDK初始化必须在应用程序调用广告SDK的其他API之前初始化广告SDK，建议在应用程序初始化的时候。 

初始化代码片段如下，还可以参考完整代码例子 **[SDK 初始化][sdk-init]**

```cpp
   AdSDK::init();
```

> 注意: 如果应用没有定义`Application`，需要自己派生一个并在`AndroidManifest.xml`中定义，可以参考 **[AndroidManifest.xml][app-android-manifest-xml]** 的**第11行**

## 后续步骤

- 查看 [[横幅广告]] 以了解横幅广告的接入

- 查看 [[插屏广告]] 以了解插屏广告的接入

- 查看 [[原生广告]] 以了解原生广告的接入

- 查看 [常见问题]() 以了解接入过程中常见问题的解决方法

- 查看 [[API说明]] 以了解详细的API说明


[sdk-init]: https://github.com/uc-union/union-ads-sdk-cocos-demo/blob/master/demo/jni/src/DemoScene.cpp#L185
