##  Environment Setup 

> Require Android SDK level **14 or above**.

For more details please see [Unity SDK integration guide](https://unityads.unity3d.com/help/monetization/integration-guide-android).

### Eclipse

Download the latest aar format SDK from [Unity GitHub](https://github.com/Applifier/unity-ads-sdk), decompress the aar SDK library file and merge into your project.

###  AndroidStudio 

1. Add the following `repositories` info to project section in `build.gradle` file, more details in **[build.gradle][global-gradle] line 22-24**

```gradle
repositories {
    maven {
        url 'https://raw.githubusercontent.com/uc-union/union-ads-maven-repository/master'
    }
}
```

2.  Add `dependencies` dependency (usually defined in `app/build.gradle`), more details in **[app/build.gradle][app-gradle]**

```gradle
dependencies {
    compile 'com.unity3d.ads:unity-ads:1.5.8'
}
```


[global-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/build.gradle#L22-L24
[app-gradle]: https://github.com/uc-union/union-ads-sdk-demo/blob/master/app/build.gradle#L59
